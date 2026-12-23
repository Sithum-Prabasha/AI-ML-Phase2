"""Paths, class names and the single experiment configuration used everywhere."""
import os
from dataclasses import asdict, dataclass
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CACHE_FILE = ROOT / "data" / "cache" / "fer2013.npz"
SPLIT_FILE = ROOT / "data" / "splits" / "split.csv"
RUNS_DIR = ROOT / "results" / "runs"
FIGURES_DIR = ROOT / "results" / "figures"
TABLES_DIR = ROOT / "results" / "tables"

# The position in this tuple is the integer label. Never reorder it.
CLASSES = ("angry", "disgust", "fear", "happy", "neutral", "sad", "surprise")
IMAGE_SIZE = 48
SEED = 42
VAL_FRACTION = 0.15


def find_dataset_dir() -> Path:
    """Return the folder that contains train/ and test/."""
    candidates = [ROOT / "data", ROOT, ROOT.parent]
    if os.environ.get("FER_DATA_DIR"):
        candidates.insert(0, Path(os.environ["FER_DATA_DIR"]))
    for folder in candidates:
        if (folder / "train").is_dir() and (folder / "test").is_dir():
            return folder
    raise FileNotFoundError(
        "No train/ and test/ folders found. Put them in the project folder or data/, or set FER_DATA_DIR."
    )


@dataclass
class TrainConfig:
    """One experiment. The defaults ARE the baseline, so an ablation run
    changes one group of fields and leaves the rest alone."""

    run_name: str = "baseline"
    # architecture
    channels: tuple = (32, 64, 128)
    hidden_units: int = 128
    batch_norm: bool = False
    dropout: float = 0.0
    # data
    augment: bool = False
    # loss and optimiser
    class_weights: bool = False
    optimizer: str = "adam"  # "adam", "adamw" or "sgd"
    lr: float = 1e-3
    weight_decay: float = 0.0
    scheduler: str = "none"  # "none" or "cosine"
    # training budget, the same for every run
    batch_size: int = 64
    max_epochs: int = 40
    patience: int = 8
    seed: int = SEED

    def to_dict(self) -> dict:
        return asdict(self)

    @classmethod
    def from_dict(cls, values: dict) -> "TrainConfig":
        values = dict(values)
        values["channels"] = tuple(values["channels"])
        return cls(**values)
