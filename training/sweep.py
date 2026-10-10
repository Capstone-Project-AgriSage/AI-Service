"""Run a batch of trainings: every architecture x every seed (x optional variants), resumable.

    python -m training.sweep --group benchmark-v1 --split splits/<split>.csv \
        --archs mobilenet_v2 mobilenet_v3_small resnet50 --seeds 1 2 3

    # variants change flags of `training.train`; the name before "=" labels the variant
    python -m training.sweep --group ablation-v1 --split ... --archs mobilenet_v2 --seeds 1 2 3 \
        --variant base= --variant size288="--input-size 288" --variant noweights="--class-weights none"

Each run is `python -m training.train` in its own process (a crash or an out-of-memory run does not stop the batch),
named `<group>.<variant>.s<seed>`. A run that already finished is skipped, so an interrupted sweep continues where
it stopped. Compare the results with `python -m training.compare --group <group>`.
"""

import argparse
import json
import shlex
import subprocess
import sys
import time
from pathlib import Path

from agrisage_ai.models import ARCHITECTURES

RUNS_DIR = Path("runs")


def run_name(group: str, variant: str, seed: int) -> str:
    return f"{group}.{variant}.s{seed}"


def is_done(name: str, arch: str) -> bool:
    for config_path in RUNS_DIR.glob("*/config.json"):
        try:
            config = json.loads(config_path.read_text(encoding="utf-8"))
        except (OSError, ValueError):
            continue
        if config.get("name") == name and config.get("arch") == arch and (config_path.parent / "metrics.json").exists():
            return True
    return False


def parse_pairs(items: list[str], what: str) -> dict[str, list[str]]:
    result = {}
    for item in items:
        key, sep, flags = item.partition("=" if what == "variant" else ":")
        if not sep or not key:
            raise SystemExit(f"--{what} expects NAME{'=' if what == 'variant' else ':'}FLAGS, got {item!r}")
        result[key] = shlex.split(flags)
    return result


def main(argv: list[str] | None = None) -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--group", required=True)
    parser.add_argument("--split", type=Path, required=True)
    parser.add_argument("--archs", nargs="+", choices=ARCHITECTURES, required=True)
    parser.add_argument("--seeds", nargs="+", type=int, default=[1, 2, 3])
    parser.add_argument("--variant", action="append", default=[], metavar="NAME=FLAGS")
    parser.add_argument("--arch-args", action="append", default=[], metavar="ARCH:FLAGS",
                        help='extra flags for one architecture, e.g. "resnet50:--batch-size 16"')
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args(argv)

    variants = parse_pairs(args.variant, "variant") or {"base": []}
    per_arch = parse_pairs(args.arch_args, "arch-args")
    jobs = [(arch, variant, seed) for variant in variants for arch in args.archs for seed in args.seeds]
    print(f"{len(jobs)} runs: {len(args.archs)} architectures x {len(variants)} variants x {len(args.seeds)} seeds")

    failed = []
    for n, (arch, variant, seed) in enumerate(jobs, 1):
        name = run_name(args.group, variant, seed)
        label = f"[{n}/{len(jobs)}] {arch} {name}"
        if is_done(name, arch):
            print(f"{label}: done already, skipped")
            continue
        command = [sys.executable, "-m", "training.train", "--split", str(args.split), "--arch", arch,
                   "--seed", str(seed), "--name", name, *variants[variant], *per_arch.get(arch, [])]
        print(f"{label}: {' '.join(command[3:])}", flush=True)
        if args.dry_run:
            continue
        started = time.time()
        code = subprocess.run(command).returncode
        minutes = (time.time() - started) / 60
        if code != 0:
            failed.append(f"{arch} {name}")
            print(f"{label}: FAILED with exit code {code} after {minutes:.1f} min", flush=True)
        else:
            print(f"{label}: finished in {minutes:.1f} min", flush=True)

    if failed:
        print("\nfailed runs (re-run the same command to retry them):")
        for item in failed:
            print(f"  {item}")
        sys.exit(1)


if __name__ == "__main__":
    main()
