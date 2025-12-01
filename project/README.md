# Data Science Project Template

This repository contains a minimal data science project template with a simple data pipeline, EDA script, and a baseline model.

Project structure:

project/
├── data/
│   └── your_file.tsv
├── src/
│   ├── data_pipeline.py
│   ├── eda.py
│   └── model_baseline.py
├── README.md
├── requirements.txt
└── .gitignore

Getting started
1) Create a virtual environment and install requirements:
   - pip install -r project/requirements.txt

2) Run the data pipeline (loads TSV, does light cleaning, saves cleaned TSV):
   - python project/src/data_pipeline.py --input project/data/your_file.tsv --output project/data/your_file.cleaned.tsv

3) Run basic EDA (prints summary and optionally saves plots):
   - python project/src/eda.py --input project/data/your_file.tsv --outdir project/data/plots

4) Run a very simple baseline model (expects a column named "target"):
   - python project/src/model_baseline.py --input project/data/your_file.tsv --target target

Notes
- The provided TSV is a tiny sample. Replace it with your real data but keep the tab delimiter. 
- Scripts are defensive: they try to run even if some optional libraries are missing, and will print helpful messages.