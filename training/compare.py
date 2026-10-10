"""Summarise a sweep: one row per (architecture, variant), mean +/- standard deviation over its seeds.

    python -m training.compare --group benchmark-v1

Writes results/<group>.md and results/<group>.json (both are committed: they are the experiment record).
"""

import argparse
import json
import statistics
import sys
from collections import defaultdict
from pathlib import Path

from training.provenance import utf8_console

RUNS_DIR = Path("runs")
RESULTS_DIR = Path("results")
LATENCY_FILE = RESULTS_DIR / "latency.json"
COVERAGE_FOR_TABLE = 0.8


def mean_sd(values: list[float]) -> tuple[float, float]:
    return statistics.fmean(values), (statistics.stdev(values) if len(values) > 1 else 0.0)


def fmt(values: list[float], digits: int = 3, percent: bool = False) -> str:
    if not values:
        return "—"
    mean, sd = mean_sd(values)
    scale = 100 if percent else 1
    spread = f" ± {sd * scale:.{digits}f}" if len(values) > 1 else ""
    return f"{mean * scale:.{digits}f}{spread}"


def collect(group: str) -> dict[tuple[str, str], list[dict]]:
    """Finished runs of the group, keyed by (architecture, variant)."""
    runs: dict[tuple[str, str], list[dict]] = defaultdict(list)
    for config_path in sorted(RUNS_DIR.glob("*/config.json")):
        try:
            config = json.loads(config_path.read_text(encoding="utf-8"))
        except (OSError, ValueError):
            continue
        parts = str(config.get("name", "")).split(".")
        if len(parts) != 3 or parts[0] != group or not (config_path.parent / "metrics.json").exists():
            continue
        metrics = json.loads((config_path.parent / "metrics.json").read_text(encoding="utf-8"))
        summary_path = config_path.parent / "train_summary.json"
        summary = json.loads(summary_path.read_text(encoding="utf-8")) if summary_path.exists() else {}
        runs[(config["arch"], parts[1])].append({"config": config, "metrics": metrics, "summary": summary,
                                                 "folder": config_path.parent.name})
    return runs


def matched(metrics: dict, target: float) -> dict | None:
    for row in metrics.get("matched_coverage", []):
        if abs(row["target_coverage"] - target) < 1e-9:
            return row
    return None


def build_rows(runs: dict, latency: dict) -> list[dict]:
    rows = []
    for (arch, variant), items in sorted(runs.items()):
        tests = [i["metrics"]["test"] for i in items if "test" in i["metrics"]]
        b1 = [m["b1_confidence"] for i in items if (m := matched(i["metrics"], COVERAGE_FOR_TABLE))]
        b2 = [m["b2_confidence_margin"] for i in items
              if (m := matched(i["metrics"], COVERAGE_FOR_TABLE)) and "b2_confidence_margin" in m]
        speed = latency.get((arch, items[0]["config"].get("input_size")), {})
        rows.append({
            "architecture": arch,
            "variant": variant,
            "seeds": sorted(i["config"]["seed"] for i in items),
            "test_photos": sorted({t["n"] for t in tests if "n" in t}),
            "ood_photos": sorted({i["metrics"]["ood_count"] for i in items if "ood_count" in i["metrics"]}),
            "test_macro_f1": [t["macro_f1"] for t in tests],
            "test_accuracy": [t["accuracy"] for t in tests],
            "test_balanced_accuracy": [t["balanced_accuracy"] for t in tests],
            "test_ece": [t["ece_calibrated"] for t in tests],
            "test_nll": [t["nll_calibrated"] for t in tests],
            "test_aurc": [t["aurc_confidence"] for t in tests if "aurc_confidence" in t],
            "b1_risk": [p["test"]["risk"] for p in b1 if "test" in p],
            "b1_coverage": [p["test"]["coverage"] for p in b1 if "test" in p],
            "b1_ood": [p["ood_accepted_rate"] for p in b1 if "ood_accepted_rate" in p],
            "b2_risk": [p["test"]["risk"] for p in b2 if "test" in p],
            "b2_coverage": [p["test"]["coverage"] for p in b2 if "test" in p],
            "b2_ood": [p["ood_accepted_rate"] for p in b2 if "ood_accepted_rate" in p],
            "temperature": [i["metrics"]["temperature"] for i in items],
            "seconds_per_epoch": [i["summary"]["seconds_per_epoch"] for i in items if "seconds_per_epoch" in i["summary"]],
            "best_epoch": [i["summary"]["best_epoch"] for i in items if "best_epoch" in i["summary"]],
            "parameters_millions": speed.get("parameters_millions"),
            "cpu_ms_median": speed.get("cpu_ms_median"),
            "runs": [i["folder"] for i in items],
        })
    return rows


def _sizes(values: list[int]) -> str:
    return "/".join(str(v) for v in values) if values else "—"


def render(group: str, rows: list[dict], latency_machine: dict | None) -> str:
    lines = [
        f"# Experiment group `{group}`", "",
        "Mean ± standard deviation over seeds. All numbers are on the **test** split (its size is in the `Test` "
        "column); thresholds were chosen on val. A different seed changes the head initialisation, the augmentation "
        "and the batch order, not the split.", "",
        "| Model | Variant | Seeds | Test | Macro F1 | Accuracy | Balanced acc. | ECE (calibrated) | NLL | AURC | "
        "Params (M) | CPU ms/photo |",
        "|---|---|---|---|---|---|---|---|---|---|---|---|",
    ]
    for r in rows:
        lines.append(
            f"| {r['architecture']} | {r['variant']} | {len(r['seeds'])} | {_sizes(r['test_photos'])} | "
            f"{fmt(r['test_macro_f1'])} | "
            f"{fmt(r['test_accuracy'])} | {fmt(r['test_balanced_accuracy'])} | {fmt(r['test_ece'])} | "
            f"{fmt(r['test_nll'])} | {fmt(r['test_aurc'], 4)} | "
            f"{r['parameters_millions'] if r['parameters_millions'] is not None else '—'} | "
            f"{r['cpu_ms_median'] if r['cpu_ms_median'] is not None else '—'} |")

    lines += ["", f"## Reject policies at {COVERAGE_FOR_TABLE:.0%} target coverage", "",
              "Risk = errors among accepted photos; out-of-scope = share of the photos of diseases the model never "
              "saw (`Out-of-scope photos`) that the policy still accepts (lower is better).", "",
              "| Model | Variant | Out-of-scope photos | B1 coverage | B1 risk | B1 out-of-scope | B2 coverage | B2 risk "
              "| B2 out-of-scope |",
              "|---|---|---|---|---|---|---|---|---|"]
    for r in rows:
        lines.append(
            f"| {r['architecture']} | {r['variant']} | {_sizes(r['ood_photos'])} | {fmt(r['b1_coverage'], 1, True)}% | "
            f"{fmt(r['b1_risk'], 1, True)}% | {fmt(r['b1_ood'], 1, True)}% | {fmt(r['b2_coverage'], 1, True)}% | "
            f"{fmt(r['b2_risk'], 1, True)}% | {fmt(r['b2_ood'], 1, True)}% |")

    lines += ["", "## Training cost", "", "| Model | Variant | s/epoch | Best epoch | Temperature |", "|---|---|---|---|---|"]
    for r in rows:
        lines.append(f"| {r['architecture']} | {r['variant']} | {fmt(r['seconds_per_epoch'], 1)} | "
                     f"{fmt(r['best_epoch'], 1)} | {fmt(r['temperature'], 2)} |")
    if latency_machine:
        lines += ["", f"Latency measured with torch {latency_machine.get('torch')} on "
                      f"{latency_machine.get('cpu_threads')} CPU threads, one photo at a time."]
    lines += ["", "Runs: " + ", ".join(f"`{name}`" for r in rows for name in r["runs"]), ""]
    return "\n".join(lines)


def main(argv: list[str] | None = None) -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--group", required=True)
    args = parser.parse_args(argv)
    utf8_console()

    runs = collect(args.group)
    if not runs:
        raise SystemExit(f"no finished runs named {args.group}.<variant>.s<seed> in {RUNS_DIR}")

    latency, machine = {}, None
    if LATENCY_FILE.exists():
        payload = json.loads(LATENCY_FILE.read_text(encoding="utf-8"))
        machine = payload.get("machine")
        latency = {(r["architecture"], r["input_size"]): r for r in payload["rows"]}

    rows = build_rows(runs, latency)
    RESULTS_DIR.mkdir(exist_ok=True)
    (RESULTS_DIR / f"{args.group}.md").write_text(render(args.group, rows, machine), encoding="utf-8")
    (RESULTS_DIR / f"{args.group}.json").write_text(json.dumps(rows, indent=2) + "\n", encoding="utf-8")
    print(render(args.group, rows, machine))


if __name__ == "__main__":
    sys.exit(main())
