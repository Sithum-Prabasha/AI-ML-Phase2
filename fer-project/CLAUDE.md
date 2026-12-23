# Project rules for Claude Code

University group coursework: PUSL3123 AI and Machine Learning, Assessment 2 (50 marks).
Goal: a PyTorch CNN that classifies 7 facial expressions from FER2013, an ablation study, and a live webcam app.
Four members work **one after another**. Each has a file: `member1.md` to `member4.md`.

Read first: this file, then your member file, then `docs/PUSL3123_Assessment_Brief_26-27.pdf` **pages 9 to 14 only**. Pages 5 to 8 are Assessment 1, which is finished. If a member file and the brief disagree, the brief wins: tell the member.

## Two phases
**Code phase (now): `member1.md` to `member4.md`.** Run from start to finish without stopping.
- Do not ask the member questions or wait for approval between steps. If something is unclear, take the safest option that follows the brief and this file, and record it in the handover note.
- If a check fails, find the cause, fix it and run it again. Never weaken a check, skip a test or invent a number to get past it.
- Stop early only if the work truly cannot continue (for example, the dataset is missing, or an earlier part is incomplete). Say exactly what is needed.
- **Long training:** run it in the background with output going to a log file, and check the log until it finishes. A normal command may time out. Do not end the session's work while training is still running.
- At the end, print a short summary: what was built, key results, problems, and what to do next.

**Report phase (later): `report_phase.md`.** All member questions, report sections and the video happen there. Do not start it during the code phase.

## Working rules
1. Do only the current member's part. Do not start the next member's work or rewrite an earlier member's code. If earlier code has a bug, make the smallest fix and record it in your handover note.
2. Work in the order of the numbered steps and run every check. Print one line per finished step.
3. Never invent a result. Every number in a table, figure or report section must come from a file in `results/`. If a run fails or scores badly, report that. A strategy that did not help is a valid finding.
4. Code must be readable: clear names, short functions, comments that explain *why*. Cite any code copied from an outside source in a comment.
5. Do not delete failed experiments. Keep their run folders. The brief says attempts can earn credit.
6. The brief says members must be able to explain anything submitted. `report_phase.md` covers this after the code is finished.

## Rules that protect the results
- **Test set**: `test` is for final scoring only. Never use it for training, early stopping, choosing settings or picking a model. Only member 4 loads it, in one step.
- **Same validation split for everyone**: `data/splits/split.csv`. Never regenerate it after member 1 finishes.
- **One change at a time** in the ablation. The defaults of `TrainConfig` in `fer/config.py` are the baseline. Do not edit those defaults after member 2 finishes.
- **Checkpoint choice**: the epoch with the highest validation **macro-F1**. Accuracy alone hides the tiny Disgust class. Always report accuracy too.
- Seed 42 for every run, unless a step says otherwise.

## Commands
Run everything from the project root. Windows: `.venv\Scripts\activate` first.
- `python -m scripts.check_setup --stage N` checks that you are ready for stage N
- `python -m pytest -q` runs the tests

Use `python -m scripts.name`, not `python scripts/name.py`, or the `fer` imports fail.
On Windows keep `num_workers=0` in every DataLoader. The data is already in memory, so workers would only slow it down.

## Code contract
Later members depend on these names and outputs. Keep them exactly.

| File | Owner | Must provide |
|---|---|---|
| `fer/config.py` | setup | paths, `CLASSES`, `SEED`, `TrainConfig` |
| `fer/utils.py` | setup | `set_seed`, `get_device`, `save_json`, `load_json` |
| `fer/data.py` | 1 | `load_cache()`, `make_split()`, `load_split()`, `get_norm_stats()`, `build_transform(augment, mean, std)`, `FERDataset`, `get_train_val_loaders(config)`, `get_test_loader(batch_size)`, `get_class_weights()` |
| `fer/models.py` | 2 | `EmotionCNN(channels, hidden_units, batch_norm, dropout)`, `build_model(config)`, `count_parameters(model)` |
| `fer/engine.py` | 2 | `train_model(config)`, `load_run(run_name)` returning `(model, checkpoint)` |
| `fer/evaluate.py` | 2 | `predict(model, loader, device)`, `compute_metrics(labels, preds)`, `plot_curves(...)`, `plot_confusion(...)` |
| `fer/experiments.py` | 3, then 4 | `EXPERIMENTS`: dict of run name to `TrainConfig` |
| `app/webcam.py` | 4 | live application |

`data/splits/split.csv` columns: `index, name, label, subset` where `index` is the row in `train_images` and `subset` is `train`, `val` or `excluded`.

Each run writes `results/runs/<run_name>/`:
- `config.json`: the full `TrainConfig`
- `history.csv`: `epoch, train_loss, train_acc, val_loss, val_acc, val_macro_f1, lr, seconds`
- `best.pt`: dict with `model_state`, `config`, `classes`, `mean`, `std`, `epoch`
- `val_metrics.json`: `accuracy, macro_precision, macro_recall, macro_f1, per_class, confusion_matrix, best_epoch, epochs_run, parameters, train_seconds, train_acc_at_best`

`best.pt` carries the config and the normalisation values so the webcam app can rebuild the exact model and preprocessing.

## Report sections (report phase only)
Each member writes their own section in `report/sections/`. The brief requires the work to be in their own words.
1. Claude fills in facts, tables and figure references from `results/`.
2. Claude asks the member their questions from `report_phase.md`, **one at a time**, and waits for the answers.
3. Claude builds the discussion from those answers and refines the language. If an answer is wrong, explain why and ask again. Do not quietly replace it.
4. Cite real sources only, Harvard style. If you cannot verify a reference, leave it out.

Word budget (3,000 maximum): introduction 150, dataset 450, baseline 650, ablation 900, real-time app 400, discussion and conclusion 400. References, appendices and individual contributions do not count.

## End of every member's code part
1. `python -m pytest -q` passes, and `python -m scripts.check_setup --stage N+1` reports ready.
2. Add a row to `docs/AI_USE_LOG.md` that says truthfully what AI did. Leave the member's own column as "to be completed by member". Do not fill in `docs/CONTRIBUTIONS.md`: each member does that in the report phase.
3. Write `docs/handover_N.md` (under one page): what was done, key numbers, decisions made without asking, problems, and observations useful for the report.
4. Remind the member how to hand over (`PLAN.md`, "Handing over").
