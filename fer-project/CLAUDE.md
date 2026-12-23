# Project rules for Claude Code

University group coursework: PUSL3123 AI and Machine Learning, Assessment 2 (50 marks).
Goal: a PyTorch CNN that classifies 7 facial expressions from FER2013, an ablation study, and a live webcam app.
Four members work **one after another**. Each has a file: `member1.md` to `member4.md`.

Read first: this file, then your member file, then `docs/PUSL3123_Assessment_Brief_26-27.pdf` **pages 9 to 14 only**. Pages 5 to 8 are Assessment 1, which is finished. If a member file and the brief disagree, the brief wins: tell the member.

## Two phases
**Code phase (now): `member1.md` to `member4.md`.** Run from start to finish without stopping.
- Do not ask the member questions or wait for approval between steps. The only exception is the Git name, email and sign-in check at the very start. If something is unclear, take the safest option that follows the brief and this file, and record it in the handover note.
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

## Git: Claude does all of it
Members 1, 2 and 3 have never used Git. Run every Git command yourself, explain in plain words, and never tell them to "just rebase" or similar.

Repository: `https://github.com/Sithum-Prabasha/AI-ML-Phase2`

The project is in the `fer-project` folder inside the repository. Always work from `fer-project`, where this file is. Git commands work from there too.

| Branch | Purpose |
|---|---|
| `main` | Project setup now, finished project at the end. Never commit here. |
| `dev` | Finished work from each member. Never commit here directly. |
| `member1-data-pipeline` | Member 1 |
| `member2-baseline-cnn` | Member 2 |
| `member3-ablation` | Member 3 |
| `member4-final-app` | Member 4 (Sithum) |

### Start (before Step 1 of the member file)
Do this first, while the member is still at the computer.
1. Check `git config user.name` and `git config user.email`. If either is empty, ask the member for their name and **the email of their own GitHub account**, and set them for this repository only. Never use another member's name or email: the history is evidence of who did what.
2. Run `git status`. If there are uncommitted changes you did not make, stop and explain them.
3. `git fetch origin`, `git checkout dev`, `git pull --ff-only`.
4. Run `python -m scripts.check_setup --stage N`. If the previous member's files are missing, their pull request has not been merged into `dev` yet. Stop and tell the member to ask Sithum to merge it.
5. Create the member's branch from `dev`: `git checkout -b BRANCH`. If it already exists, switch to it and continue from where it stopped.
6. `git push -u origin BRANCH` straight away. A GitHub sign-in window may open: ask the member to sign in with their own account. If access is denied, they must accept Sithum's collaborator invitation in their email.
7. Tell the member: "Setup is done. You can leave me running now."

### Commits
- Commit after each finished piece of work, using the list below. That gives 5 to 10 commits per member. Each commit must be real, working progress. Never make empty commits or split one change into pieces to raise the number.
- **Message: one short line only**, such as `Add train and validation split`. No description or body. No `Co-Authored-By` line, no "Generated with" line. AI use is declared in `docs/AI_USE_LOG.md` instead, so that file must be complete.
- Before each commit, check `git status` and add only the files that belong to that step. Never add the dataset, `data/cache/*.npz`, `.venv`, or any file over 50 MB.
- Push after every commit. If a push fails because of the internet, keep working and push again later.

| Member | Commits, in order |
|---|---|
| 1 | data audit; train and validation split; normalisation and transforms; dataset and loaders; class weights and augmentation figure; data tests; AI log and handover note |
| 2 | CNN model; metrics; plots; training engine; training command; baseline results and figures; model tests; AI log and handover note |
| 3 | experiment definitions and test; ablation runner; results for e1; e2; e3; e4; comparison tables and figures; AI log and handover note |
| 4 | extra experiment definitions; e5 and e6 results; combined model results; final model choice; test results; webcam app; webcam tests; README; packaging script; AI log and handover note |

### Finish
1. Check that everything is committed and pushed: `git status` is clean and `git log origin/BRANCH..HEAD` is empty.
2. Print the member's pull request link, ready to click:
   - Member 1: https://github.com/Sithum-Prabasha/AI-ML-Phase2/compare/dev...member1-data-pipeline?expand=1
   - Member 2: https://github.com/Sithum-Prabasha/AI-ML-Phase2/compare/dev...member2-baseline-cnn?expand=1
   - Member 3: https://github.com/Sithum-Prabasha/AI-ML-Phase2/compare/dev...member3-ablation?expand=1
   - Member 4: https://github.com/Sithum-Prabasha/AI-ML-Phase2/compare/dev...member4-final-app?expand=1
3. Tell them: "Open this link, check that it says **base: dev**, click the green **Create pull request** button, then message Sithum." Do not merge it yourself.

### Never do these
Force push, `git reset --hard`, rebase, amend a pushed commit, delete a branch, or push to `main` or `dev`. If there is a merge conflict, stop, explain it simply, and tell the member to contact Sithum.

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
4. Follow "Git: Finish" above and give the member their pull request link.
