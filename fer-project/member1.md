# Member 1: Data pipeline (20%)

**You deliver:** a checked dataset, one fixed train/validation split, preprocessing, and data loaders everybody uses.
**Marks:** Task 1, requirements 1 and 2. **Before you:** setup is done. **After you:** Member 2 trains the baseline.

**To start:** open Claude Code in the project folder and type `Read member1.md and complete all of it without stopping to ask me questions`.

---
## Instructions for Claude Code
**Git first:** read `CLAUDE.md` and do "Git: Start" before anything else. Then commit and push after each finished piece of work, as listed there.

Read `CLAUDE.md` first, then pages 9 to 14 of the brief in `docs/`. Create `fer/data.py` using the names in the code contract.

### Step 1: Check the setup
Run `python -m scripts.check_setup --stage 1` and `python -m pytest -q`. If the cache is missing, ask the member to get `fer2013.npz` from Sithum, or build it as in `README.md`.

### Step 2: Audit the data
Write `scripts/audit_data.py`. It saves:
- `results/tables/class_distribution.csv`: count and percentage per class, for train and test
- `results/tables/data_audit.json`: image size, exact duplicates (hash the pixels), duplicates with **different labels**, images in both train and test, near-blank images (pixel standard deviation below 1)
- `results/figures/class_distribution.png`: bar chart of train and test
- `results/figures/sample_grid.png`: a few random training images per class, with class names

**Check:** totals are 28,709 train and 7,178 test. A trial run found 27,473 unique training images, 39 duplicate groups with conflicting labels, 568 test images that also exist in train, and 703 training images that also exist in test. If your numbers differ, find out why before continuing.

### Step 3: Make the split
In `fer/data.py`, write `make_split()`. Starting from the provided training images only:
1. Mark as `excluded` every training image whose pixels also appear in the test set. Otherwise the model would be tested on faces it memorised.
2. Mark as `excluded` every image in a duplicate group with conflicting labels, since the true label is unknown.
3. In the remaining duplicate groups, keep one copy and exclude the rest. Otherwise copies could land in both train and validation.
4. Split what is left into 85% `train` and 15% `val`, stratified by class, seed 42.

Save `data/splits/split.csv` with a row for all 28,709 images. **Never modify the test set.** The brief requires the provided test folder, so only training copies are dropped. If the split file exists, `make_split()` must refuse to overwrite it unless called with `force=True`.

**Check:** 26,912 images kept: 22,875 train and 4,037 validation. No image hash is shared between train, validation and test.

### Step 4: Preprocessing and loaders
Still in `fer/data.py`:
- `get_norm_stats()`: mean and standard deviation (0 to 1 scale) from the `train` subset **only**, saved in `data/splits/norm_stats.json`
- `build_transform(augment, mean, std)`: convert to a 1x48x48 float tensor and normalise. With `augment=True`, first apply a random horizontal flip, rotation up to 10 degrees, and shift up to 10%. Include an explicit resize to 48x48 so any input size works.
- `FERDataset`: in-memory images, labels and a transform
- `get_train_val_loaders(config)`: augments training data only if `config.augment`. Validation is never augmented. Shuffle training data with a generator seeded from `config.seed`.
- `get_test_loader(batch_size)`: no shuffling, no augmentation
- `get_class_weights()`: `N / (7 * class_count)` from the `train` subset, as a float tensor

Save `results/figures/augmentation_examples.png`: a few faces, each beside several augmented versions. Look at it: faces must still look natural.

### Step 5: Tests
Write `tests/test_data.py`. Test: split sizes, no shared hashes across the three sets, batch shape `(64, 1, 48, 48)` and dtype, normalised training data has mean near 0 and standard deviation near 1, validation output is identical on two reads, class weights are largest for Disgust.

### Step 6: Finish
Follow "End of every member's code part" in `CLAUDE.md`, with N = 1. Then tell the member: "Your part is finished. Open the link, create the pull request, and message Sithum."
