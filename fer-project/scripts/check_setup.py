"""Check that this computer and the project are ready for a given stage.

python -m scripts.check_setup --stage 1     (before member 1 starts)
python -m scripts.check_setup --stage 5     (all code finished)
"""
import argparse
import importlib
import shutil
import sys

from fer.config import CACHE_FILE, ROOT

PACKAGES = ("torch", "torchvision", "numpy", "pandas", "matplotlib", "sklearn", "PIL", "cv2", "pytest")

# What each stage must leave behind for the next one.
OUTPUTS = {
    1: [
        "fer/data.py",
        "data/splits/split.csv",
        "results/tables/class_distribution.csv",
        "results/tables/data_audit.json",
        "results/figures/class_distribution.png",
        "results/figures/sample_grid.png",
        "results/figures/augmentation_examples.png",
        "tests/test_data.py",
        "docs/handover_1.md",
    ],
    2: [
        "fer/models.py",
        "fer/engine.py",
        "fer/evaluate.py",
        "scripts/train.py",
        "results/runs/baseline/config.json",
        "results/runs/baseline/history.csv",
        "results/runs/baseline/best.pt",
        "results/runs/baseline/val_metrics.json",
        "results/figures/baseline_curves.png",
        "results/figures/baseline_confusion_val.png",
        "tests/test_model.py",
        "docs/handover_2.md",
    ],
    3: [
        "fer/experiments.py",
        "scripts/run_ablation.py",
        "results/runs/e1_batch_norm/val_metrics.json",
        "results/runs/e2_dropout/val_metrics.json",
        "results/runs/e3_augment/val_metrics.json",
        "results/runs/e4_class_weights/val_metrics.json",
        "results/tables/ablation.csv",
        "results/figures/ablation_comparison.png",
        "results/figures/ablation_curves.png",
        "docs/handover_3.md",
    ],
    4: [
        "results/final_model.json",
        "results/tables/test_results.csv",
        "results/figures/final_confusion_test.png",
        "app/webcam.py",
        "tests/test_webcam.py",
        "scripts/evaluate_test.py",
        "scripts/package.py",
        "submission/source_code.zip",
        "docs/handover_4.md",
    ],
}


def report(ok, message, problems):
    print(("  OK    " if ok else "  FAIL  ") + message)
    if not ok:
        problems.append(message)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--stage", type=int, choices=range(1, 6), default=1)
    stage = parser.parse_args().stage
    problems = []

    print("Environment")
    report(sys.version_info >= (3, 10), f"Python {sys.version.split()[0]} (need 3.10+)", problems)
    for name in PACKAGES:
        try:
            module = importlib.import_module(name)
            report(True, f"{name} {getattr(module, '__version__', '')}", problems)
        except ImportError:
            report(False, f"{name} missing: pip install -r requirements.txt", problems)
    try:
        import torch

        print(f"  INFO  CUDA GPU available to PyTorch: {torch.cuda.is_available()}")
        if shutil.which("nvidia-smi") and not torch.cuda.is_available():
            print("  INFO  NVIDIA GPU found but this PyTorch is CPU-only.")
            print("        Get the CUDA install command from https://pytorch.org/get-started/locally/")
    except ImportError:
        pass

    print("Data")
    report(CACHE_FILE.is_file(), "data/cache/fer2013.npz (or run: python -m scripts.build_cache)", problems)

    for earlier in range(1, stage):
        print(f"Outputs of member {earlier}")
        for relative in OUTPUTS[earlier]:
            report((ROOT / relative).is_file(), relative, problems)

    print(f"\n{len(problems)} problem(s)" if problems else f"\nReady for stage {stage}")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
