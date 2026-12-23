# Plan: code first, report later

**Official deadline in the brief: 12 January 2027, 16:00** for the code, report and video together. We finish the code first, then do the report and video.

## Who does what

| Order | Who | Share | Part | Brief | Hands over |
|---|---|---|---|---|---|
| 0 | Sithum | setup | Structure, shared code, plan (done) | | This folder |
| 1 | Member 1 | 20% | Data pipeline: audit, split, preprocessing, loaders | Task 1, points 1-2 | Clean split and data loaders |
| 2 | Member 2 | 20% | Baseline CNN: model, training, evaluation | Task 1, points 3-7 | Trained baseline and its scores |
| 3 | Member 3 | 20% | Ablation study: four improvement experiments | Task 2 | Four trained models and comparison |
| 4 | Sithum | 40% | Code: extra experiments, final model, webcam app. Later: report assembly, video, submission | Tasks 2-3 and all deliverables | Submission |

## Timetable

| When | Work | Finished when |
|---|---|---|
| **Wed 23 Dec** | Members 1, 2 and 3, one straight after another. Member 3's training can run into the evening | `python -m scripts.check_setup --stage 4` reports ready |
| **Thu 24 Dec** | Sithum: Parts A, B and C, then the webcam check | `submission/source_code.zip` exists and the app works live |
| **From Fri 25 Dec** | Report phase: every member answers their questions, then report and video | Everything uploaded to the DLE |

If someone is late, the next person moves by the same amount. Do not skip checks to catch up.

## How to do your part
1. Get the latest project folder from the person before you. Put it somewhere simple like `C:\fer-project`, **not inside OneDrive**.
2. Open a terminal in the folder and run the setup commands in `README.md`.
3. Start Claude Code in that folder by typing `claude`.
4. Type: `Read member1.md and complete all of it without stopping to ask me questions` (use your own number).
5. Leave it running, but look back now and then: Claude Code may ask permission to run a command. Keep the laptop plugged in with sleep turned off.
6. When it finishes, read the summary and hand over the project.
7. **After all code is done**, do your part of `report_phase.md`. You must be able to explain your part.

## Handing over
**We use a private GitHub repository.** `main` holds the setup and later the finished project. Everyone works on `dev`, one person at a time. Commit from your own GitHub account, because the history shows who did what.
- First time: `git clone REPO_URL`, `cd` into the folder, then `git checkout dev`
- **Get the dataset:** `fer2013.npz` (79 MB) is not on GitHub. Sithum shares it once by Google Drive. Put it in `data/cache/`.
- Start: `git checkout dev` and `git pull`
- Finish: `git add -A`, `git commit -m "Member 1: data pipeline"`, `git push`
- At the very end, Sithum merges `dev` into `main`.

**Alternative: ZIP.** Delete `.venv`, zip the folder, send it. Only one person edits at a time.

## Video (all four take part, 4 to 5 minutes)

| Time | Who | Content |
|---|---|---|
| 0:00-0:40 | Member 1 | Problem, dataset, imbalance, duplicates |
| 0:40-1:30 | Member 2 | CNN, training, baseline result |
| 1:30-2:20 | Member 3 | Ablation findings |
| 2:20-4:30 | Sithum | Final model, live webcam demo, limitations |

Anyone who cannot join live records their own part and sends it to Sithum.

## Biggest risks
- **Test data leaking into training.** 568 of the 7,178 provided test images are exact copies of training images. Member 1 removes the training copies. The test folder is never changed.
- **Slow training.** On a 2-core CPU with no GPU, the baseline took about 40 seconds per epoch in our trial, so about 10 minutes in total. Four ablation runs should take roughly one to two hours on a similar machine. No GPU is required.
- **AI declaration.** Keep the lecturer's approval email and fill in `docs/AI_USE_LOG.md` as you go.
