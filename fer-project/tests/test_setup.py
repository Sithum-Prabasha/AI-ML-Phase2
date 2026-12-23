"""Checks on the shared setup."""
import numpy as np
import pytest

from fer.config import CACHE_FILE, CLASSES, TrainConfig


def test_config_round_trip():
    config = TrainConfig(run_name="x", channels=(8, 16), dropout=0.3)
    assert TrainConfig.from_dict(config.to_dict()) == config


@pytest.mark.skipif(not CACHE_FILE.is_file(), reason="cache not built")
def test_cache_matches_provided_dataset():
    with np.load(CACHE_FILE) as cache:
        train, test = cache["train_labels"], cache["test_labels"]
        assert cache["train_images"].shape == (28709, 48, 48)
        assert cache["test_images"].shape == (7178, 48, 48)
    assert np.bincount(train, minlength=len(CLASSES)).tolist() == [3995, 436, 4097, 7215, 4965, 4830, 3171]
    assert np.bincount(test, minlength=len(CLASSES)).tolist() == [958, 111, 1024, 1774, 1233, 1247, 831]
