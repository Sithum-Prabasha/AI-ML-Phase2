# Member 4: Sithum, final 40%

**You deliver now:** extra experiments, the final model, test scores, the webcam app and the packaged source code. The report and video come later, in `report_phase.md`.
**Marks:** the rest of Task 2 and the application in Task 3. **Before you:** Members 1 to 3.

**To start:** open Claude Code in the project folder and type `Read member4.md and complete all of it without stopping to ask me questions`. Plug in your laptop and turn off sleep. When it finishes, do the 5-minute webcam check at the end yourself.

---
## Instructions for Claude Code
**Git first:** read `CLAUDE.md` and do "Git: Start" before anything else. Then commit and push after each finished piece of work, as listed there.

Read `CLAUDE.md`, all three handover notes, then pages 9 to 14 of the brief in `docs/`. Complete Parts A, B and C in order.

## Part A: Final model

**A1. Check the inheritance.** Run `python -m scripts.check_setup --stage 4` and `python -m pytest -q`. Check that `split.csv` was not regenerated (22,875 train and 4,037 validation) and that all runs share the same budget settings. Record anything suspicious in the handover note. Stop only if results are missing or the test set was used.

**A2. Three more experiments.** Add to `fer/experiments.py`:

| Run name | Change | Question |
|---|---|---|
| `e5_wider` | `channels=(64, 128, 256)` | Is the model too small? |
| `e6_optimiser` | `optimizer="adamw"`, `weight_decay=1e-2`, `scheduler="cosine"` | Does a better training recipe help? |
| `e7_combined` | the changes that helped in e1 to e6 | Do the gains add up? |

Train e5 and e6 first. Build e7 from every strategy in e1 to e6 that raised validation macro-F1 by at least 0.5 percentage points over the baseline, write the reason in the handover note, then train it. If class weights raised macro-F1 but lowered accuracy by more than 2 points, leave them out and note the trade-off. e6 changes a group of settings, so describe it as one "training recipe", not a single-factor test.

If e7 stops at the 40-epoch limit while still improving, run `e7b_longer` with `max_epochs=80` and say so in the report. Extra seeds (43 and 44) for the baseline and best run are optional. Skip them now and list them as possible later work.

**A3. Select.** Pick the run with the highest **validation** macro-F1. If two are within 1 percentage point, prefer the smaller model, because it must run live. Rerun `compare_runs`. Save `results/final_model.json` with the run name, scores and reason. **After this the choice is locked.**

**A4. Test once.** Write `scripts/evaluate_test.py`. It scores exactly two models on the test set, the baseline and the locked final model. Save `results/tables/test_results.csv` (accuracy, macro precision, recall, F1, per-class recall) and `results/figures/final_confusion_test.png`. Do not go back and change the model because of these numbers. If test is much worse than validation, that is a finding to discuss.

## Part B: Webcam app

Write `app/webcam.py`, with small functions that can be tested without a camera:
1. Open the webcam. Show a clear message if it is missing or busy. Options: `--camera`, `--run`, `--record FILE.mp4`, `--image FILE`.
2. Detect faces in the grayscale frame using OpenCV's `haarcascade_frontalface_default.xml` (from `cv2.data.haarcascades`).
3. Crop each face with a small margin, stay inside the frame, resize to 48x48, and use **the same preprocessing as validation**, with `mean` and `std` from `best.pt`. Different preprocessing is the most common cause of a good model failing live.
4. Predict with `model.eval()` and no gradients. Apply softmax for the confidence score.
5. Draw a box, the expression and confidence %, a small bar chart of all 7 probabilities, and FPS. Average probabilities over the last few frames to reduce flicker, and reset when the face disappears.
6. `q` quits, `s` saves a screenshot to `results/figures/`. Always release the camera.

Do not mirror the image given to the model in a way that differs from the display. If the display is mirrored, text must stay readable.

Write `tests/test_webcam.py`: crops at the frame edge work, no face does not crash, and the app's preprocessing gives the same tensor as the validation transform for a dataset image.

Test the app without a person: run it with `--image` on an enlarged dataset face or a synthetic frame, and confirm it draws a result or handles "no face" cleanly. Do not claim that live recognition works: only the member can check that.

## Part C: Package the code

**C1.** Complete "Running" in `README.md` with the exact commands to prepare data, train, compare, evaluate and start the webcam app. Record the installed versions in `requirements.txt`, but keep them installable on other computers (no `+cu` suffixes). Remove the "Team" line, which points to files that are not submitted.
**C2.** Write `scripts/package.py` to create `submission/source_code.zip`: code, README, split files, results, and the `best.pt` of the final model. Exclude `.venv`, caches, `.git`, the dataset, the member files, `report_phase.md`, `PLAN.md` and `CLAUDE.md`. The README must say where the dataset goes and that AI assistance is declared in the report.
**C3.** Unzip it into a new temporary folder, make a fresh environment, follow only the README, and check that the tests pass and the app runs with `--image`. Tests that need the dataset or a run that is not in the ZIP must skip with a clear message, not fail.
**C4.** Follow "End of every member's code part" in `CLAUDE.md`, with N = 4 (`python -m scripts.check_setup --stage 5` checks the code).

Finish by telling the member to do the check below.

---
## Sithum: the 5-minute check only you can do
1. Run the webcam command from `README.md`.
2. Check that a box follows your face and the label and confidence % appear.
3. Try happy, surprise, neutral, sad, angry, fear and disgust. Some will be wrong, and that is normal.
4. Press `q`. The camera must switch off.

If something breaks, paste the error into Claude Code. If it works, the code is ready.
