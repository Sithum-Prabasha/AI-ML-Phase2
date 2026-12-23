"""Pack the provided train/ and test/ image folders into one .npz file.

Reading 35,887 small files every epoch is slow, and one file is easier to hand
to the next member. No image is changed, dropped or moved between partitions.

Run from the project root:  python -m scripts.build_cache
"""
import numpy as np
from PIL import Image

from fer.config import CACHE_FILE, CLASSES, IMAGE_SIZE, find_dataset_dir


def load_partition(folder):
    """Return (images, labels, relative file names) for train/ or test/."""
    images, labels, names = [], [], []
    for label, class_name in enumerate(CLASSES):
        for path in sorted((folder / class_name).glob("*.jpg")):
            with Image.open(path) as image:
                pixels = np.asarray(image.convert("L"), dtype=np.uint8)
            if pixels.shape != (IMAGE_SIZE, IMAGE_SIZE):
                raise ValueError(f"{path} has unexpected size {pixels.shape}")
            images.append(pixels)
            labels.append(label)
            names.append(f"{folder.name}/{class_name}/{path.name}")
    return np.stack(images), np.array(labels, dtype=np.int64), np.array(names)


def main():
    root = find_dataset_dir()
    arrays = {}
    for part in ("train", "test"):
        images, labels, names = load_partition(root / part)
        arrays[f"{part}_images"] = images
        arrays[f"{part}_labels"] = labels
        arrays[f"{part}_names"] = names
        counts = np.bincount(labels, minlength=len(CLASSES))
        print(part, len(labels), dict(zip(CLASSES, counts.tolist())))
    CACHE_FILE.parent.mkdir(parents=True, exist_ok=True)
    np.savez_compressed(CACHE_FILE, **arrays)
    print(f"Saved {CACHE_FILE} ({CACHE_FILE.stat().st_size / 1e6:.0f} MB)")


if __name__ == "__main__":
    main()
