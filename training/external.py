"""Evaluate a trained run on external datasets, with the temperature and thresholds it froze on the source data.

    python -m training.external --run runs/<run> --source mendeley-kx9rx8p2mz-v1 mendeley-sjkptpgv79-v1

An external dataset (training.sources, role "external") comes from other places, cameras and seasons than the data
the model was trained and tuned on. Nothing here fits anything: the temperature and the (confidence, margin)
thresholds are read from the run's metrics.json, where they were chosen on source validation only (Task 4 §18, §22).

What it reports, per external source:
  - accuracy, per-class recall, macro F1 over the classes the source actually has, confusion matrix, ECE;
  - the frozen policies (B1 confidence only, B2 confidence + margin) at each coverage target: coverage and risk on the
    external photos next to the source test numbers, and how many photos of diseases outside the five classes
    (Tungro, Narrow Brown Spot, ...) the policy still accepts;
  - near-duplicates between the external photos and the source train / val / test photos (a leak would inflate it).
A class the source does not have is absent from the denominators; predicting it for another class is still an error.
Writes external_<source>.json and .md into the run folder.
"""

import argparse
import csv
import json
import sys
from pathlib import Path

import imagehash
import numpy as np
import torch
from PIL import Image
from sklearn.metrics import confusion_matrix, f1_score, precision_recall_fscore_support
from torch.utils.data import DataLoader

from agrisage_ai.calibration import confidence_and_margin, expected_calibration_error, softmax
from agrisage_ai.labels import CLASS_CODES
from agrisage_ai.models import build_model, pick_device
from training.backgrounds import PaperMasks
from training.data import NOT_A_CLASS, CachedPhotos, Record, read_split
from training.evaluate import COVERAGE_TARGETS, selective
from training.prepare import SPLITS_DIR, cache_dir
from training.provenance import utf8_console
from training.sources import SOURCES

NEAR_COPY_DISTANCE = 6


def logits_for(model, records: list[Record], config: dict, device, batch_size: int = 64) -> np.ndarray:
    paper = config.get("paper_background", "keep")  # the run's own evaluation view, paper removed or not
    dataset = CachedPhotos(records, config["cache_short_side"], config["input_size"], config["resize_short_side"],
                           train=False, paper=paper,
                           masks=PaperMasks(config["cache_short_side"]) if paper == "replace" else None)
    loader = DataLoader(dataset, batch_size=batch_size, shuffle=False, num_workers=0)
    out = []
    with torch.inference_mode():
        for images, _ in loader:
            out.append(model(images.to(device)).float().cpu().numpy())
    return np.concatenate(out) if out else np.zeros((0, len(CLASS_CODES)))


def phashes(records: list[Record], short_side: int) -> np.ndarray:
    values = []
    for r in records:
        with Image.open(cache_dir(r.source, short_side) / f"{r.sha1}.jpg") as image:
            values.append(int(str(imagehash.phash(image)), 16))
    return np.array(values, dtype=np.uint64)


def near_duplicates(external: np.ndarray, internal: np.ndarray) -> int:
    """How many external photos have a source train/val/test photo within NEAR_COPY_DISTANCE pHash bits."""
    if len(external) == 0 or len(internal) == 0:
        return 0
    distance = np.bitwise_count(external[:, None] ^ internal[None, :])
    return int((distance.min(axis=1) <= NEAR_COPY_DISTANCE).sum())


def classification(probabilities: np.ndarray, targets: np.ndarray) -> dict:
    predicted = probabilities.argmax(axis=1)
    present = sorted(set(targets.tolist()))
    labels = list(range(len(CLASS_CODES)))
    precision, recall, f1, support = precision_recall_fscore_support(
        targets, predicted, labels=labels, zero_division=0)
    return {
        "n": int(len(targets)),
        "accuracy": round(float((predicted == targets).mean()), 4),
        "macro_f1_present_classes": round(float(f1_score(targets, predicted, labels=present, average="macro",
                                                         zero_division=0)), 4),
        "ece": round(expected_calibration_error(probabilities, targets), 4),
        "mean_confidence": round(float(probabilities.max(axis=1).mean()), 4),
        "per_class": {
            CLASS_CODES[i]: {"precision": round(float(precision[i]), 4), "recall": round(float(recall[i]), 4),
                             "f1": round(float(f1[i]), 4), "support": int(support[i])}
            for i in present
        },
        "confusion_matrix": confusion_matrix(targets, predicted, labels=labels).tolist(),
        "present_classes": [CLASS_CODES[i] for i in present],
    }


def frozen_policies(metrics: dict) -> list[dict]:
    """The B1 / B2 thresholds chosen on source val, with their source-test numbers, from the run's metrics.json."""
    rows = []
    for row in metrics.get("matched_coverage", []):
        for key, name in (("b1_confidence", "B1"), ("b2_confidence_margin", "B2")):
            if key in row:
                rows.append({"policy": name, "target_coverage": row["target_coverage"],
                             "min_confidence": row[key]["min_confidence"], "min_margin": row[key]["min_margin"],
                             "source_test": row[key].get("test"), "source_ood": row[key].get("ood_accepted_rate")})
    return rows


def group_of(split_path: Path) -> dict[str, str]:
    """sha1 -> near-copy group of an eval split (read_split does not keep the group column)."""
    with open(split_path, newline="", encoding="utf-8") as stream:
        return {row["sha1"]: row["group"] for row in csv.DictReader(stream)}


def one_per_group(records: list[Record], groups: dict[str, str]) -> list[int]:
    """Positions of the first photo of every near-copy group. Sources made by cropping and flipping a few originals
    have far fewer independent photos than files; counting one per group shows the number that is not inflated."""
    seen, picked = set(), []
    for i, r in enumerate(records):
        g = groups.get(r.sha1, r.sha1)
        if g not in seen:
            seen.add(g)
            picked.append(i)
    return picked


def ood_report(probs: np.ndarray, records: list[Record], groups: dict[str, str],
               deployed_policy: tuple[float, float] | None) -> dict:
    """What the model answers for photos of things it has no class for (pests, other diseases), and how often a policy
    would let such an answer through. Folder = the parent directory of the photo in the source."""
    predicted = probs.argmax(axis=1)
    confidence, margin = confidence_and_margin(probs)
    accepted = np.zeros(len(records), dtype=bool)
    if deployed_policy is not None:
        accepted = (confidence >= deployed_policy[0]) & (margin >= deployed_policy[1])

    def summarise(mask: np.ndarray) -> dict:
        n = int(mask.sum())
        counts = {CLASS_CODES[i]: int((predicted[mask] == i).sum()) for i in range(len(CLASS_CODES))}
        return {"n": n, "predicted": counts, "mean_confidence": round(float(confidence[mask].mean()), 4) if n else None,
                "accepted_by_deployed_policy": round(float(accepted[mask].mean()), 4) if n else None}

    folders = np.array([Path(r.relative_path).parent.name for r in records])
    picked = np.zeros(len(records), dtype=bool)
    picked[one_per_group(records, groups)] = True
    return {
        "all": summarise(np.ones(len(records), dtype=bool)),
        "one_photo_per_group": summarise(picked),
        "by_folder": {folder: summarise(folders == folder) for folder in sorted(set(folders.tolist()))},
    }


def evaluate_source(run: Path, source_key: str, model, config: dict, metrics: dict, device,
                    temperature: float | None = None, deployed_policy: tuple[float, float] | None = None) -> dict:
    source = SOURCES[source_key]
    split_path = SPLITS_DIR / f"{source_key}-eval.csv"
    if not split_path.exists():
        raise SystemExit(f"{split_path} not found; run: python -m training.prepare --source {source_key}")
    records = read_split(split_path)
    in_scope = [r for r in records if r.split == "external"]
    ood = [r for r in records if r.split == "ood"]
    index = {code: i for i, code in enumerate(CLASS_CODES)}
    targets = np.array([index[r.label] for r in in_scope])
    temperature = temperature if temperature is not None else metrics["temperature"]

    probs = softmax(logits_for(model, in_scope, config, device), temperature)
    ood_probs = softmax(logits_for(model, ood, config, device), temperature) if ood else None
    result = {"source": source_key, "title": source.title, "licence": source.licence,
              "temperature": temperature, "in_scope": classification(probs, targets) if in_scope else None}
    groups = group_of(split_path)
    if in_scope:
        picked = one_per_group(in_scope, groups)
        result["one_photo_per_group"] = classification(probs[picked], targets[picked])
    if deployed_policy is not None:
        c, m = deployed_policy
        result["deployed_policy"] = {"min_confidence": c, "min_margin": m,
                                     "in_scope": selective(probs, targets, c, m) if in_scope else None}
        if ood_probs is not None:
            conf, marg = confidence_and_margin(ood_probs)
            result["deployed_policy"]["ood_accepted_rate"] = round(float(((conf >= c) & (marg >= m)).mean()), 4)
    if ood:
        result["out_of_scope"] = ood_report(ood_probs, ood, groups, deployed_policy)

    internal = [r for r in read_split(SPLITS_DIR / Path(config["split"]).name) if r.split in ("train", "val", "test")]
    result["near_duplicates_of_source"] = {
        "external_photos": len(in_scope) + len(ood),
        "with_a_source_photo_within_distance": near_duplicates(
            phashes(in_scope + ood, config["cache_short_side"]), phashes(internal, config["cache_short_side"])),
        "distance": NEAR_COPY_DISTANCE,
    }

    policies = []
    for policy in frozen_policies(metrics):
        applied = {**policy, "external": selective(probs, targets, policy["min_confidence"], policy["min_margin"])
                   if in_scope else None}
        if ood_probs is not None:
            confidence, margin = confidence_and_margin(ood_probs)
            accepted = (confidence >= policy["min_confidence"]) & (margin >= policy["min_margin"])
            applied["external_ood_accepted_rate"] = round(float(accepted.mean()), 4)
            applied["ood_count"] = int(len(ood_probs))
        policies.append(applied)
    result["frozen_policies"] = policies
    return result


def render_ood(result: dict) -> list[str]:
    o = result["out_of_scope"]
    lines = ["## Photos of things the model has no class for", "",
             f"{o['all']['n']} photos ({o['one_photo_per_group']['n']} counting one per near-copy group). Every answer "
             "is wrong by construction: the question is which wrong answer, and whether the policy lets it through.", "",
             "| Folder | Photos | Called | Mean confidence | Accepted by the deployed policy |", "|---|---|---|---|---|"]
    rows = list(o["by_folder"].items()) + [("**all**", o["all"])]
    for folder, v in rows:
        top = sorted(v["predicted"].items(), key=lambda kv: -kv[1])[:2]
        called = ", ".join(f"{k} {c / v['n']:.0%}" for k, c in top if c)
        accepted = f"{v['accepted_by_deployed_policy']:.0%}" if v["accepted_by_deployed_policy"] is not None else "—"
        lines.append(f"| {folder} | {v['n']} | {called} | {v['mean_confidence']:.2f} | {accepted} |")
    lines.append("")
    return lines


def render(run_name: str, result: dict) -> str:
    s, r = result, result["in_scope"]
    lines = [
        f"# External evaluation — {run_name} on {s['source']}", "",
        f"{s['title']} ({s['licence']}). Temperature {s['temperature']} and thresholds frozen on the source data.", "",
    ]
    near = s["near_duplicates_of_source"]
    if r is None:
        lines += ["This source has no photo of the five classes; only the out-of-scope section applies.",
                  f"- near-duplicates of source photos (pHash ≤ {near['distance']}): "
                  f"{near['with_a_source_photo_within_distance']} of {near['external_photos']}", ""]
    else:
        lines += [
            f"- {r['n']} in-scope photos; classes present: {', '.join(r['present_classes'])}",
            f"- accuracy **{r['accuracy']:.4f}**, macro F1 over present classes **{r['macro_f1_present_classes']:.4f}**, "
            f"ECE {r['ece']:.4f}, mean confidence {r['mean_confidence']:.3f}",
            f"- counting one photo per near-copy group ({s['one_photo_per_group']['n']} groups): accuracy "
            f"**{s['one_photo_per_group']['accuracy']:.4f}**, macro F1 "
            f"{s['one_photo_per_group']['macro_f1_present_classes']:.4f}",
            f"- near-duplicates of source photos (pHash ≤ {near['distance']}): "
            f"{near['with_a_source_photo_within_distance']} of {near['external_photos']}", "",
            "| Class | Precision | Recall | F1 | Photos |", "|---|---|---|---|---|",
        ]
        for code, m in r["per_class"].items():
            lines.append(f"| {code} | {m['precision']:.3f} | {m['recall']:.3f} | {m['f1']:.3f} | {m['support']} |")
        lines += ["", "Confusion matrix (rows = true, columns = predicted, class order of the model):", "", "```"]
        lines += [" ".join(f"{v:4d}" for v in row) for row in r["confusion_matrix"]]
        lines += ["```", ""]
    if "deployed_policy" in s:
        d = s["deployed_policy"]
        accepted = (f"accepts {d['in_scope']['coverage']:.1%} of the photos, {d['in_scope']['risk']:.1%} of those are "
                    "wrong; " if d["in_scope"] else "")
        lines += ["## Deployed policy", "",
                  f"confidence >= {d['min_confidence']}, margin >= {d['min_margin']}: {accepted}"
                  f"accepts {d.get('ood_accepted_rate', 0):.1%} of the out-of-scope photos.", ""]
    if "out_of_scope" in s:
        lines += render_ood(s)
    if r is not None:
        lines += ["## Frozen reject policies", "",
                  "| Policy | Target coverage | min_confidence | min_margin | Source test cov. / risk | "
                  "External cov. / risk | Source out-of-scope accepted | External out-of-scope accepted |",
                  "|---|---|---|---|---|---|---|---|"]
        for p in s["frozen_policies"]:
            src, ext = p["source_test"], p["external"]
            source_cell = f"{src['coverage']:.1%} / {src['risk']:.1%}" if src else "—"
            source_ood = f"{(p['source_ood'] or 0):.0%}" if src else "—"
            lines.append(
                f"| {p['policy']} | {p['target_coverage']:.0%} | {p['min_confidence']} | {p['min_margin']} | "
                f"{source_cell} | {ext['coverage']:.1%} / {ext['risk']:.1%} | {source_ood} | "
                f"{p.get('external_ood_accepted_rate', 0):.0%} |")
        lines.append("")
    return "\n".join(lines)


def main(argv: list[str] | None = None) -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--run", type=Path, required=True)
    parser.add_argument("--source", nargs="+", required=True, choices=sorted(SOURCES))
    parser.add_argument("--device", default="auto")
    parser.add_argument("--temperature", type=float,
                        help="use this temperature instead of the run's (e.g. the exported artifact's 1.8672)")
    parser.add_argument("--policy", type=float, nargs=2, metavar=("MIN_CONFIDENCE", "MIN_MARGIN"),
                        help="also report this deployed policy")
    parser.add_argument("--tag", default="", help="added to the output file names (external_<source><tag>.md)")
    args = parser.parse_args(argv)
    utf8_console()

    config = json.loads((args.run / "config.json").read_text(encoding="utf-8"))
    metrics_path = args.run / "metrics.json"
    if not metrics_path.exists():
        raise SystemExit(f"{args.run}: no metrics.json; run training.evaluate first")
    metrics = json.loads(metrics_path.read_text(encoding="utf-8"))

    device = pick_device(args.device)
    model = build_model(config["arch"], len(CLASS_CODES), pretrained=False, dropout=config["dropout"])
    model.load_state_dict(torch.load(args.run / "best.pt", map_location="cpu", weights_only=True))
    model.to(device).eval()

    for key in args.source:
        if SOURCES[key].role != "external":
            raise SystemExit(f"{key} is an internal source; it is part of training, not an external test")
        result = evaluate_source(args.run, key, model, config, metrics, device, args.temperature,
                                 tuple(args.policy) if args.policy else None)
        (args.run / f"external_{key}{args.tag}.json").write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
        text = render(args.run.name, result)
        (args.run / f"external_{key}{args.tag}.md").write_text(text, encoding="utf-8")
        print(text)


if __name__ == "__main__":
    sys.exit(main())
