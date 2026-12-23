# Facial Expression Recognition (PUSL3123 Assessment 2)

A CNN trained on FER2013 that recognises seven facial expressions, with a live webcam demo.

**Team:** start with `PLAN.md`, then open your own `memberN.md`.

## Setup
Needs Python 3.10 or newer. Run from this folder.

Windows:
```
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
python -m scripts.check_setup --stage 1
```
macOS/Linux: use `source .venv/bin/activate` for the second line.

**NVIDIA GPU (optional):** the normal Windows install of PyTorch is CPU-only. Get the CUDA command from https://pytorch.org/get-started/locally/. A CPU is enough for this project, just slower.

**OpenCV** is kept below version 5 because version 5 removed the `CascadeClassifier` face detector from the main package.

## Dataset
`data/cache/fer2013.npz` holds every provided image, unchanged, in one file. To rebuild it, put the DLE `train/` and `test/` folders in `data/` and run `python -m scripts.build_cache`.

## Running
Member 4 completes this section with the final training, evaluation and webcam commands.

## Structure
```
fer/       data, model, training and evaluation code
scripts/   commands to run
app/       webcam application
tests/     automated checks
data/      cached dataset and the train/validation split
results/   runs, figures, tables
report/    report sections
docs/      assessment brief, contributions, AI log, handover notes
```
