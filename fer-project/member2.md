# Member 2: Baseline CNN (20%)

**You deliver:** the CNN, the training and evaluation code, and a trained baseline that every later experiment is compared with.
**Marks:** Task 1, requirements 3 to 7. **Training time:** about 10 minutes on a 2-core CPU in a trial. **Before you:** Member 1 made the split and loaders. **After you:** Member 3 improves your model.

**To start:** open Claude Code in the project folder and type `Read member2.md and complete all of it without stopping to ask me questions`.

---
## Instructions for Claude Code
**Git first:** read `CLAUDE.md` and do "Git: Start" before anything else. Then commit and push after each finished piece of work, as listed there.

Read `CLAUDE.md`, `docs/handover_1.md`, then pages 9 to 14 of the brief in `docs/`.

### Step 1: Check the setup
Run `python -m scripts.check_setup --stage 2` and `python -m pytest -q`. Fix problems before continuing. Do not regenerate the split.

### Step 2: Build the model
In `fer/models.py`, write `EmotionCNN`. For each number in `channels`: 3x3 convolution with padding 1, optional batch norm, ReLU, 2x2 max pooling. Then flatten, a linear layer of `hidden_units`, ReLU, optional dropout, and a linear layer with 7 outputs. Work out the flattened size from the number of blocks, because later experiments change the depth.

`batch_norm` and `dropout` are switched **off** in the baseline. They exist so Member 3 can switch them on without editing your code. The model returns raw scores (logits), not softmax, because `CrossEntropyLoss` applies it.

**Check:** the baseline `(32, 64, 128)` with 128 hidden units has exactly **683,527** parameters, and input `(2, 1, 48, 48)` gives output `(2, 7)`.

### Step 3: Evaluation code
In `fer/evaluate.py`:
- `predict()`: labels, predictions and probabilities
- `compute_metrics()`: accuracy, macro precision, recall and F1, per-class values, confusion matrix. Use scikit-learn with `zero_division=0`.
- `plot_curves()`: training and validation loss, and training and validation accuracy, with the best epoch marked
- `plot_confusion()`: percentages by true class, with labelled axes

### Step 4: Training code
In `fer/engine.py`, write `train_model(config)`. It must respect **every** field of `TrainConfig`, including the ones the baseline leaves off: optimiser (`adam`, `adamw`, `sgd` with momentum 0.9), weight decay, `cosine` scheduler over `max_epochs`, and class-weighted loss. Raise an error for an unknown option.

Each epoch: train, evaluate on validation, add a row to `history.csv`, and save `best.pt` when validation macro-F1 improves. Stop after `patience` epochs without improvement. Always calculate validation loss **without** class weights, so runs are comparable. At the end, reload the best epoch and write every file in the "Each run writes" list in `CLAUDE.md`. Also write `load_run(run_name)`.

`scripts/train.py` takes `--run NAME`. For now it accepts only `baseline`. Refuse to overwrite a finished run unless `--force` is given.

**Check before the real training:** the model can reach over 95% training accuracy on 64 images. If it cannot, the training code has a bug.

### Step 5: Train the baseline
Time one epoch and print an estimate. A trial on a 2-core CPU took about 40 seconds per epoch. Then run `python -m scripts.train --run baseline`.

**Check:** the same design in a trial scored about 53% accuracy and 0.47 macro-F1 (best epoch 7, stopped at 15, about 10 minutes in total) on validation. Yours will differ slightly. If accuracy is below 45% or above 70%, look for a bug or a data leak before continuing.

Create `results/figures/baseline_curves.png` and `results/figures/baseline_confusion_val.png`. Do **not** touch the test set: Member 4 scores the baseline and final model on it together.

### Step 6: Tests
Write `tests/test_model.py`: parameter count, output shape for 2, 3 and 4 blocks, batch norm and dropout appear only when switched on, metrics are right on a small hand-made example, and a saved run loads and gives the same predictions.

### Step 7: Finish
Follow "End of every member's code part" in `CLAUDE.md`, with N = 2. Then tell the member: "Your part is finished. Open the link, create the pull request, and message Sithum."
