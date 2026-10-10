"""Temperature and thresholds chosen on photos from a source the model did not train on.

    python -m training.shift_calibration --runs runs/<hold-hx6> runs/<hold-kx9> runs/<hold-sjk> --name shift-v1

A model's own validation split comes from the sources it trained on, so the temperature and thresholds picked there
describe photos like the training ones. The leave-one-source-out runs (`training.pool` splits, one source held out)
measured how that goes on a new source: accuracy fell from 0.9+ to 0.4-0.6 while the confidences stayed high. This
tool pools the held-out answers of those runs and finds
  - the temperature that fits them (one number, to be used with a model trained the same way on all sources);
  - the (confidence, margin) pairs that keep the error rate among accepted photos within a target, with the
    coverage that costs, and how the pair chosen on two held-out sources behaves on the third.
The numbers are an estimate for "a source the model has not seen", not a guarantee for Vietnamese fields.
"""

import argparse
import json
import sys
from pathlib import Path

import numpy as np

from agrisage_ai.calibration import confidence_and_margin, expected_calibration_error, fit_temperature, nll, softmax
from training.evaluate import (
    CONFIDENCE_GRID,
    MARGIN_GRID,
    MIN_ACCEPTED,
    _apply,
    choose_thresholds,
    load_logits,
    selective,
)

TARGET_RISKS = (0.05, 0.10, 0.20, 0.30)


def choose(probabilities: np.ndarray, targets: np.ndarray, target_risk: float) -> dict:
    """The pair with the most coverage whose risk stays within `target_risk` (ties: the lower thresholds)."""
    fits = []
    for c in CONFIDENCE_GRID:
        for m in MARGIN_GRID:
            s = selective(probabilities, targets, c, m)
            if s["risk"] <= target_risk and s["accepted"] >= MIN_ACCEPTED:
                fits.append({"min_confidence": c, "min_margin": m, **s})
    if not fits:
        return {"target_risk": target_risk, "found": False}
    best = max(fits, key=lambda s: (s["coverage"], -s["min_confidence"], -s["min_margin"]))
    return {"target_risk": target_risk, "found": True, **best}


def risk_by_confidence(probabilities: np.ndarray, targets: np.ndarray, shares=(0.01, 0.05, 0.10, 0.20, 0.50, 1.0)) -> dict:
    """Error rate among the most confident `share` of the photos: if confidence helped, it would grow with `share`."""
    confidence, _ = confidence_and_margin(probabilities)
    order = np.argsort(-confidence, kind="stable")
    wrong = probabilities.argmax(axis=1)[order] != targets[order]
    return {f"{share:.0%}": round(float(wrong[: max(1, int(round(share * len(wrong))))].mean()), 4) for share in shares}


def fold_summary(logits: np.ndarray, targets: np.ndarray, temperature: float) -> dict:
    probabilities = softmax(logits, temperature)
    confidence, _ = confidence_and_margin(probabilities)
    return {
        "n": int(len(targets)),
        "accuracy": round(float((probabilities.argmax(axis=1) == targets).mean()), 4),
        "mean_confidence": round(float(confidence.mean()), 4),
        "ece": round(expected_calibration_error(probabilities, targets), 4),
        "nll": round(nll(logits, targets, temperature), 4),
    }


def analyse(folds: dict[str, dict], in_domain_temperatures: dict[str, float]) -> dict:
    """`folds`: name -> {logits, targets, ood_logits (optional)} of the photos of the held-out source."""
    names = list(folds)
    logits = np.concatenate([folds[n]["logits"] for n in names])
    targets = np.concatenate([folds[n]["targets"] for n in names])
    temperature = fit_temperature(logits, targets)

    per_fold = {}
    for name in names:
        f = folds[name]
        # The temperature fitted on the OTHER folds only: how well one fitted on unseen sources carries to another.
        others = [n for n in names if n != name]
        t_other = fit_temperature(np.concatenate([folds[n]["logits"] for n in others]),
                                  np.concatenate([folds[n]["targets"] for n in others]))
        per_fold[name] = {
            "in_domain_temperature": round(in_domain_temperatures[name], 4),
            "temperature_from_other_sources": round(t_other, 4),
            "with_in_domain_temperature": fold_summary(f["logits"], f["targets"], in_domain_temperatures[name]),
            "with_pooled_temperature": fold_summary(f["logits"], f["targets"], temperature),
            "with_temperature_from_other_sources": fold_summary(f["logits"], f["targets"], t_other),
        }

    probabilities = softmax(logits, temperature)
    ood = [softmax(folds[n]["ood_logits"], temperature) for n in names if folds[n].get("ood_logits") is not None]
    ood_probabilities = np.concatenate(ood) if ood else None
    policies = []
    for risk in TARGET_RISKS:
        chosen = choose(probabilities, targets, risk)
        if chosen["found"]:
            c, m = chosen["min_confidence"], chosen["min_margin"]
            if ood_probabilities is not None:
                conf, marg = confidence_and_margin(ood_probabilities)
                chosen["ood_accepted_rate"] = round(float(((conf >= c) & (marg >= m)).mean()), 4)
            # Chosen on the other two sources, applied to this one.
            chosen["leave_one_source_out"] = {}
            for name in names:
                others = [n for n in names if n != name]
                t_other = per_fold[name]["temperature_from_other_sources"]
                p_other = softmax(np.concatenate([folds[n]["logits"] for n in others]), t_other)
                t_other_targets = np.concatenate([folds[n]["targets"] for n in others])
                again = choose(p_other, t_other_targets, risk)
                if again["found"]:
                    applied = selective(softmax(folds[name]["logits"], t_other), folds[name]["targets"],
                                        again["min_confidence"], again["min_margin"])
                    chosen["leave_one_source_out"][name] = {
                        "min_confidence": again["min_confidence"], "min_margin": again["min_margin"],
                        "chosen_on_coverage": again["coverage"], "chosen_on_risk": again["risk"],
                        "held_out_coverage": applied["coverage"], "held_out_risk": applied["risk"],
                    }
        policies.append(chosen)

    return {
        "sources": names,
        "photos": int(len(targets)),
        "temperature": round(temperature, 4),
        "pooled": fold_summary(logits, targets, temperature),
        "risk_among_most_confident": {
            "pooled": risk_by_confidence(probabilities, targets),
            **{n: risk_by_confidence(softmax(folds[n]["logits"], temperature), folds[n]["targets"]) for n in names},
        },
        "per_source": per_fold,
        "policies": policies,
    }


def recalibrate_metrics(
    metrics: dict, val: dict, test: dict | None, ood: dict | None, temperature: float, source: str
) -> dict:
    """A copy of a run's metrics.json with `temperature` replaced and the threshold candidates re-chosen on val.

    The in-domain temperature stays under `temperature_in_domain`; thresholds are in terms of the probabilities the
    service will return, i.e. the ones softened by the new temperature.
    """
    val_probabilities = softmax(val["logits"], temperature)
    val_targets = val["targets"].astype(int)
    test_probabilities = softmax(test["logits"], temperature) if test is not None else None
    test_targets = test["targets"].astype(int) if test is not None else None
    ood_probabilities = softmax(ood["logits"], temperature) if ood is not None else None
    candidates = []
    for c in choose_thresholds(val_probabilities, val_targets):
        candidates.append(_apply(c, test_probabilities, test_targets, ood_probabilities) if c["found"] else c)
    return {
        **metrics,
        "temperature": round(float(temperature), 4),
        "temperature_in_domain": metrics["temperature"],
        "temperature_source": source,
        "policy_candidates": candidates,
        "val_with_new_temperature": fold_summary(val["logits"], val_targets, temperature),
        "test_with_new_temperature": fold_summary(test["logits"], test_targets, temperature) if test is not None else None,
    }


def render(name: str, result: dict) -> str:
    lines = [
        f"# Shift calibration `{name}`", "",
        f"Held-out photos pooled from {len(result['sources'])} leave-one-source-out runs "
        f"({result['photos']} photos): {', '.join(result['sources'])}.", "",
        f"**Temperature fitted on photos of unseen sources: {result['temperature']}.** "
        f"Pooled: accuracy {result['pooled']['accuracy']}, mean confidence {result['pooled']['mean_confidence']}, "
        f"ECE {result['pooled']['ece']}.", "",
        "## Calibration of each held-out source", "",
        "| Held-out source | T in-domain | ECE with it | T from the other sources | ECE with it | Accuracy | Mean confidence (in-domain T) |",
        "|---|---|---|---|---|---|---|",
    ]
    for source, f in result["per_source"].items():
        lines.append(
            f"| {source} | {f['in_domain_temperature']} | {f['with_in_domain_temperature']['ece']} "
            f"| {f['temperature_from_other_sources']} | {f['with_temperature_from_other_sources']['ece']} "
            f"| {f['with_in_domain_temperature']['accuracy']} | {f['with_in_domain_temperature']['mean_confidence']} |")
    lines += ["", "## Is confidence a usable signal on an unseen source?", "",
              "Error rate among the most confident share of the answers (with the temperature above). If confidence "
              "helped, the rate would rise with the share; a rate that starts high means the confident answers are "
              "not the correct ones.", "",
              "| Held-out source | most confident 1% | 5% | 10% | 20% | 50% | all |", "|---|---|---|---|---|---|---|"]
    for source, rates in result["risk_among_most_confident"].items():
        lines.append(f"| {source} | " + " | ".join(f"{rates[k]:.0%}" for k in ("1%", "5%", "10%", "20%", "50%", "100%")) + " |")
    lines += ["", "## Thresholds for a target error rate among accepted photos", "",
              "Chosen on the pooled held-out answers. `LOSO` = the pair chosen on the other two sources, then applied to "
              "the third (coverage / risk there). Out-of-scope = share of photos of diseases the model never saw that "
              "this pair still accepts.", "",
              "| Target risk | Confidence | Margin | Coverage | Risk | Out-of-scope accepted | LOSO coverage / risk per source |",
              "|---|---|---|---|---|---|---|"]
    for p in result["policies"]:
        if not p["found"]:
            lines.append(f"| {p['target_risk']:.0%} | not reachable | | | | | |")
            continue
        loso = "; ".join(
            f"{s}: {v['held_out_coverage']:.0%} / {v['held_out_risk']:.0%}" for s, v in p["leave_one_source_out"].items())
        lines.append(
            f"| {p['target_risk']:.0%} | {p['min_confidence']} | {p['min_margin']} | {p['coverage']:.1%} | {p['risk']:.1%} "
            f"| {p.get('ood_accepted_rate', float('nan')):.1%} | {loso} |")
    lines.append("")
    return "\n".join(lines)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--runs", type=Path, nargs="+", required=True, help="one run per held-out source")
    parser.add_argument("--name", required=True)
    parser.add_argument("--out", type=Path, default=Path("results"))
    args = parser.parse_args(argv)

    folds, temperatures = {}, {}
    for run in args.runs:
        config = json.loads((run / "config.json").read_text(encoding="utf-8"))
        metrics = json.loads((run / "metrics.json").read_text(encoding="utf-8"))
        test, ood = load_logits(run, "test"), load_logits(run, "ood")
        if test is None:
            raise SystemExit(f"{run}: no logits_test.npz")
        label = Path(config["split"]).stem.replace("pool-hold-", "hold-")
        folds[label] = {"logits": test["logits"], "targets": test["targets"].astype(int),
                        "ood_logits": ood["logits"] if ood is not None else None}
        temperatures[label] = float(metrics["temperature"])

    result = analyse(folds, temperatures)
    result["runs"] = [r.name for r in args.runs]
    args.out.mkdir(exist_ok=True)
    (args.out / f"{args.name}.json").write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    markdown = render(args.name, result) + "\nRuns: " + ", ".join(f"`{r}`" for r in result["runs"]) + "\n"
    (args.out / f"{args.name}.md").write_text(markdown, encoding="utf-8")
    print(markdown)
    return 0


if __name__ == "__main__":
    sys.exit(main())
