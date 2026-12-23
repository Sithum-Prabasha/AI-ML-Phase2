# Member 3: Ablation study (20%)

**You deliver:** four fair experiments, each changing **one** thing in the baseline, and a clear comparison of what helped.
**Marks:** Task 2, the largest part of it (the brief asks for at least four strategies). **Training time:** roughly one to two hours on a CPU. **Before you:** Member 2 trained the baseline. **After you:** Sithum builds the final model from your findings.

**To start:** open Claude Code in the project folder and type `Read member3.md and complete all of it without stopping to ask me questions`. Plug in your laptop and turn off sleep.

---
## Instructions for Claude Code
**Git first:** read `CLAUDE.md` and do "Git: Start" before anything else. Then commit and push after each finished piece of work, as listed there.

Read `CLAUDE.md`, `docs/handover_1.md`, `docs/handover_2.md`, then pages 9 to 14 of the brief in `docs/`.

### Step 1: Check the setup
Run `python -m scripts.check_setup --stage 3` and `python -m pytest -q`. Read `results/runs/baseline/val_metrics.json`: that is the score to beat.

### Step 2: Define the experiments
In `fer/experiments.py`, create `EXPERIMENTS`. Each entry changes only the listed field from the `TrainConfig` defaults:

| Run name | The one change | Problem it targets |
|---|---|---|
| `baseline` | none | reference, already trained |
| `e1_batch_norm` | `batch_norm=True` | slow or unstable training |
| `e2_dropout` | `dropout=0.5` | overfitting |
| `e3_augment` | `augment=True` | overfitting, limited data |
| `e4_class_weights` | `class_weights=True` | class imbalance, especially Disgust |

Let `scripts/train.py` accept any name in `EXPERIMENTS`. Write `tests/test_experiments.py`, which proves each of e1 to e4 differs from the baseline in exactly one setting besides `run_name`.

### Step 3: Run them
Write `scripts/run_ablation.py`. It trains every experiment that is not finished, one after another, skipping finished runs, so it can be stopped and restarted. If one run crashes, log it and continue.

Time one epoch and print an estimate. On a 2-core CPU an epoch took about 40 seconds in a trial. Augmentation usually needs more epochs because it overfits later.

If the laptop is too slow, the member can use Google Colab with a free GPU instead: upload the project as a ZIP, run the same command there, and bring back `results/runs/`. Record in the handover note that Colab was used. For timing comparisons, the baseline must be timed on the same machine.

**Check:** four run folders, each with all the files in the contract. Nothing used the test set.

### Step 4: Compare
Write `scripts/compare_runs.py`. It reads the run folders and creates:
- `results/tables/ablation.csv`: accuracy, macro precision, recall, F1, change from baseline in percentage points, Disgust recall, training accuracy at the best epoch, gap between training and validation accuracy, best epoch, parameters, training time
- `results/figures/ablation_comparison.png`: accuracy and macro-F1 for every run
- `results/figures/ablation_curves.png`: validation loss per epoch for every run on one chart
- `results/figures/ablation_recall_by_class.png`: heatmap of recall, runs by classes

It must include any later run automatically, because Member 4 adds more.

One seed per run means small differences can be luck. Validation has 4,037 images, so accuracy has a margin of roughly 1.5 percentage points either way. Do not call a smaller difference a real improvement.

### Step 5: Finish
Follow "End of every member's code part" in `CLAUDE.md`, with N = 3. The handover note must recommend which strategies to combine. Then tell the member: "Your part is finished. Open the link, create the pull request, and message Sithum."
