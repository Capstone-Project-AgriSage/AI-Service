import json

import pytest

from training import compare, sweep


def test_variants_become_flag_lists():
    parsed = sweep.parse_pairs(["base=", 'size288=--input-size 288', 'two=--class-weights none --dropout 0.3'],
                               "variant")
    assert parsed == {
        "base": [],
        "size288": ["--input-size", "288"],
        "two": ["--class-weights", "none", "--dropout", "0.3"],
    }


def test_per_architecture_flags_split_on_the_first_colon():
    assert sweep.parse_pairs(["resnet50:--batch-size 16"], "arch-args") == {"resnet50": ["--batch-size", "16"]}


def test_a_malformed_pair_is_refused():
    with pytest.raises(SystemExit):
        sweep.parse_pairs(["noseparator"], "variant")


def test_run_names_carry_group_variant_and_seed():
    assert sweep.run_name("benchmark-v1", "base", 2) == "benchmark-v1.base.s2"


def make_run(root, folder: str, name: str, arch: str, seed: int, f1: float, with_metrics: bool = True):
    run = root / folder
    run.mkdir(parents=True)
    (run / "config.json").write_text(json.dumps({"name": name, "arch": arch, "seed": seed, "input_size": 224}))
    if with_metrics:
        test = {"macro_f1": f1, "accuracy": f1, "balanced_accuracy": f1, "ece_calibrated": 0.05,
                "nll_calibrated": 0.3, "aurc_confidence": 0.02}
        policy = {"min_confidence": 0.8, "min_margin": 0.0, "test": {"coverage": 0.8, "risk": 0.03},
                  "ood_accepted_rate": 0.4}
        (run / "metrics.json").write_text(json.dumps({
            "temperature": 1.3, "test": test,
            "matched_coverage": [{"target_coverage": 0.8, "b1_confidence": policy, "b2_confidence_margin": policy}],
        }))
        (run / "train_summary.json").write_text(json.dumps({"best_epoch": 12, "seconds_per_epoch": 9.5}))


def test_compare_groups_finished_runs_by_architecture(tmp_path, monkeypatch):
    runs = tmp_path / "runs"
    make_run(runs, "a", "benchmark-v1.base.s1", "mobilenet_v2", 1, 0.90)
    make_run(runs, "b", "benchmark-v1.base.s2", "mobilenet_v2", 2, 0.92)
    make_run(runs, "c", "benchmark-v1.base.s1", "resnet50", 1, 0.95)
    make_run(runs, "d", "benchmark-v1.base.s3", "mobilenet_v2", 3, 0.0, with_metrics=False)  # unfinished
    make_run(runs, "e", "other-group.base.s1", "mobilenet_v2", 1, 0.5)
    make_run(runs, "f", "baseline", "mobilenet_v2", 1, 0.5)  # not named by a sweep
    monkeypatch.setattr(compare, "RUNS_DIR", runs)

    grouped = compare.collect("benchmark-v1")
    assert sorted(grouped) == [("mobilenet_v2", "base"), ("resnet50", "base")]
    assert len(grouped[("mobilenet_v2", "base")]) == 2

    rows = compare.build_rows(grouped, {("mobilenet_v2", 224): {"parameters_millions": 2.2, "cpu_ms_median": 31.0}})
    mobilenet = next(r for r in rows if r["architecture"] == "mobilenet_v2")
    assert mobilenet["seeds"] == [1, 2]
    assert mobilenet["test_macro_f1"] == [0.90, 0.92]
    assert mobilenet["cpu_ms_median"] == 31.0
    assert mobilenet["b1_risk"] == [0.03, 0.03]

    text = compare.render("benchmark-v1", rows, None)
    assert "0.910 ± 0.014" in text  # mean ± sd of 0.90 and 0.92
    assert "| resnet50 | base | 1 |" in text


def test_fmt_shows_spread_only_for_several_seeds():
    assert compare.fmt([0.5]) == "0.500"
    assert compare.fmt([]) == "—"
    assert compare.fmt([0.03, 0.05], 1, percent=True) == "4.0 ± 1.4"
