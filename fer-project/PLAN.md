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
You do not need to know Git. Claude Code does it for you.

**Once only:**
1. Install [Git](https://git-scm.com/downloads), [Python 3.10 or newer](https://www.python.org/downloads/) and Claude Code. Make a GitHub account if you do not have one.
2. Accept Sithum's GitHub invitation in your email.

**When it is your turn** (Sithum will tell you):
1. Open a terminal and run this. Do not put the project inside OneDrive.
   ```
   git clone -b dev https://github.com/Sithum-Prabasha/AI-ML-Phase2.git C:\ai-ml-phase2
   cd C:\ai-ml-phase2\fer-project
   ```
2. Put `fer2013.npz` (Sithum shares it by Google Drive) in the `data\cache` folder.
3. Run the setup commands in `README.md`.
4. Type `claude`, then: `Read member1.md and complete all of it without stopping to ask me questions` (use your own number).
5. Stay for the first few minutes. It may ask for your name and email, and a GitHub sign-in window may open. Use **your own** account.
6. Then leave it running, but look back now and then in case it asks permission to run a command. Keep the laptop plugged in with sleep turned off.
7. At the end it gives you a link. Open it, check that it says **base: dev**, click **Create pull request**, and message Sithum.
8. **After all code is done**, do your part of `report_phase.md`. You must be able to explain your part.

## Sithum: after each member
1. Open the pull request. Check that it goes into `dev` and that the member's handover note is there.
2. Click **Merge pull request** (choose "Create a merge commit", not "Squash", so every commit stays visible).
3. Tell the next member to start. **They must not start before the merge**, or they will not have the previous work.
4. At the very end, open a pull request from `dev` into `main` and merge it.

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
