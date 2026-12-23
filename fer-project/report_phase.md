# Report phase: after all the code is finished

Each member does their own part. This is where Claude asks questions. Allow about 30 to 45 minutes each. Members can do it in any order, because the code no longer changes.

**To start:** open Claude Code in the finished project folder and type `Read report_phase.md and do the part for Member 1` (use your own number).

---
## Instructions for Claude Code
Read `CLAUDE.md`, all handover notes, and pages 9 to 14 of the brief in `docs/`. Do only the part for the member who asked. Follow "Report sections" in `CLAUDE.md`: ask one question at a time, wait, and use the member's answers.

For each member:
1. Give a simple 5-minute walkthrough of the code and results in their part.
2. Ask the **report questions**, then write their section.
3. Ask the **explain-it questions**. Correct mistakes kindly.
4. Ask what they personally did, then fill in their rows in `docs/CONTRIBUTIONS.md` and `docs/AI_USE_LOG.md` truthfully. If most of the code was written by AI, the log must say so.

### Member 1: `report/sections/1_dataset.md` (450 words)
Cover: dataset, class distribution, duplicates and how they were handled, split, preprocessing, augmentation. Include the table and figures.

Report questions:
1. Which class will be hardest for the model, and why?
2. Why do we need a validation set as well as a test set?
3. Why is it a problem that test images also appear in the training folder?
4. Why would we flip a face left to right, but not upside down?

Explain it: What does normalisation do, and why use only training data to calculate it? What does "stratified" mean? How many images did we exclude, and why?

### Member 2: `report/sections/2_baseline.md` (650 words)
Cover: architecture table with output sizes, reasons for the design, loss, optimiser and settings, results, curves, confusion matrix, main errors, limitations. Show the member both baseline figures first.

Report questions:
1. Where does the model start to overfit, and how can you tell?
2. Which two expressions are confused most? Why might they look alike?
3. How well does it do on Disgust, and why?
4. What would you change first to improve this model?

Explain it: What does a convolutional layer do that a normal linear layer does not? What does max pooling do? What is the difference between precision and recall? Why choose the best epoch by macro-F1?

### Member 3: `report/sections/3_ablation.md` (700 words, leaving 200 for Sithum)
Cover: method and what stayed constant, results table, figures, and for each strategy its effect, advantage, limitation and influence on generalisation. Show the table and charts first.

Report questions:
1. Which strategy helped most? Did that surprise you?
2. Which reduced the gap between training and validation accuracy, and what does that tell us?
3. What did class weights do to Disgust, and what did it cost the other classes?
4. Did anything make the model worse or make no difference? Why might that be?

Explain it: What is an ablation study, and why change only one thing at a time? How does dropout reduce overfitting? Why compare on validation and not on the test set?

### Member 4 (Sithum)

**Live trial first.** Perform each expression 5 times in good light and record `results/tables/live_trial.csv` (`expression, attempt, predicted, confidence`). Record real results, including failures. Also try dim light and a side angle. Save 2 to 4 screenshots. Only use people who agreed to appear.

**Sections.** `4_realtime.md` (400 words: pipeline, face detection, preprocessing, live results), the last 200 words of `3_ablation.md` (e5 to e7 and the final choice), `0_introduction.md` (150 words) and `5_conclusion.md` (400 words: findings, limitations, improvements, ethics). Ethics must say that predictions describe visible expressions, **not** real emotions (the brief says this directly), and cover label noise and possible demographic bias.

Report questions:
1. Which expressions worked live, which failed, and why?
2. Why do live results differ from the test scores?
3. What are the three most important findings of the project?
4. What would you do with more time?

Explain it: Why this final model? Why use the test set only once? What are the ethical limits of this system?

**Assemble.** Start only when all sections exist. Build `report/report.docx`: title page, contents, sections, individual contributions, references, and appendices (signed AI declaration form, lecturer's email). Keep one consistent voice without changing any member's meaning. Number every figure and table and mention each in the text. Check that every number matches a file in `results/`, the count is at most 3,000 words (excluding references, appendices and contributions), and every reference is real. Export `report/report.pdf` and look at every page. Complete the declaration from `docs/AI_USE_LOG.md`, including A7 for coding. The member signs it.

**Video.** Write `docs/video_script.md` from the timings in `PLAN.md`: short points per speaker, not sentences to read aloud. Show several live expressions, including one that fails, and explain why. The final file is MP4, 4:00 to 5:00.

**Final checklist**
- [ ] Report is a PDF, at most 3,000 words, with individual contributions
- [ ] Signed AI declaration and lecturer's email are in the appendix
- [ ] Video is MP4, 4 to 5 minutes, and all four members take part
- [ ] Report, code and video show the same numbers
- [ ] `submission/source_code.zip` was rebuilt if any code changed
- [ ] All three files are uploaded to the DLE and the confirmation is saved
