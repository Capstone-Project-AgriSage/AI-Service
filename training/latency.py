"""Size and speed of each architecture on this machine (AI master document §51: measure, do not guess).

    python -m training.latency

Latency does not depend on the trained weights, so untrained models are measured. One photo at a time on CPU, which
is how the service runs on the demo machine. Writes results/latency.json (read by training.compare).
"""

import argparse
import json
import platform
import statistics
import sys
import time
from pathlib import Path

import torch

from agrisage_ai.labels import CLASS_CODES
from agrisage_ai.models import ARCHITECTURES, build_model

RESULTS_DIR = Path("results")


def measure(architecture: str, input_size: int, device: torch.device, warmup: int, repeats: int) -> dict:
    model = build_model(architecture, len(CLASS_CODES), pretrained=False).to(device).eval()
    parameters = sum(p.numel() for p in model.parameters())
    sample = torch.randn(1, 3, input_size, input_size, device=device)
    timings = []
    with torch.inference_mode():
        for i in range(warmup + repeats):
            started = time.perf_counter()
            model(sample)
            if device.type == "cuda":
                torch.cuda.synchronize()
            if i >= warmup:
                timings.append((time.perf_counter() - started) * 1000)
    timings.sort()
    return {
        "architecture": architecture,
        "input_size": input_size,
        "parameters_millions": round(parameters / 1e6, 2),
        "size_mb_fp32": round(parameters * 4 / 1e6, 1),
        f"{device.type}_ms_median": round(statistics.median(timings), 1),
        f"{device.type}_ms_p95": round(timings[int(0.95 * (len(timings) - 1))], 1),
    }


def main(argv: list[str] | None = None) -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--archs", nargs="+", default=list(ARCHITECTURES), choices=ARCHITECTURES)
    parser.add_argument("--input-size", type=int, nargs="+", default=[224])
    parser.add_argument("--repeats", type=int, default=50)
    parser.add_argument("--warmup", type=int, default=10)
    parser.add_argument("--out", type=Path, default=RESULTS_DIR / "latency.json")
    args = parser.parse_args(argv)

    rows = []
    for architecture in args.archs:
        for size in args.input_size:
            row = measure(architecture, size, torch.device("cpu"), args.warmup, args.repeats)
            if torch.cuda.is_available():
                row.update({k: v for k, v in measure(architecture, size, torch.device("cuda"), args.warmup,
                                                     args.repeats).items() if k.startswith("cuda")})
            rows.append(row)
            print(row)

    args.out.parent.mkdir(parents=True, exist_ok=True)
    payload = {
        "machine": {"processor": platform.processor(), "cpu_threads": torch.get_num_threads(),
                    "torch": torch.__version__,
                    "gpu": torch.cuda.get_device_name(0) if torch.cuda.is_available() else None},
        "rows": rows,
    }
    args.out.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    print(f"wrote {args.out}")


if __name__ == "__main__":
    sys.exit(main())
