# AI_Programming_Project

## Student Details

Name: Teddy Musyoki

Registration Number: 250608DAI

## 📊 AI Data Analyzer (notebook)

[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/codebyted/AI_Programming_Project/blob/main/AI_data_analyzer.ipynb)

[`AI_data_analyzer.ipynb`](AI_data_analyzer.ipynb) is a menu-driven data analyzer built with **Pandas** and **Matplotlib**. It runs in Google Colab or in a local Jupyter notebook.

> The Streamlit web app with automatic cleaning (missing values, duplicates, correlation, histograms and bar charts) is a separate project: [AI_Programming_Project_Data_Analyzer](https://github.com/codebyted/AI_Programming_Project_Data_Analyzer).

## 🚀 Features

The menu offers:

| Option | What it does |
| --- | --- |
| 1. Load Dataset | Load a **CSV** or **Excel** (`.xlsx`, `.xls`) file. In Colab a file picker opens. Elsewhere you type the file's path. |
| 2. Show Basic Info | First rows, column names and shape |
| 3. Clean Data | Tidy numeric columns: whole numbers become integers, other values are rounded to 2 decimals |
| 4. Show Summary Stats | Descriptive statistics, with the same number formatting |
| 5. Visualize Data | Line plot of a numeric column you choose |
| 6. Exit | Leave the menu |

## ▶️ How to Run

**Google Colab:** click the badge above, run the cell, then choose options by number.

**Locally:**

```bash
pip install -r requirements.txt notebook
jupyter notebook AI_data_analyzer.ipynb
```

Run the cell, choose `1` and type the path of your CSV or Excel file.

## 🧪 Tests

```bash
pip install -r requirements.txt pytest
pytest
```

The tests run the menu with scripted input on small sample files.

## 📜 License

This project is open-source and free to use for educational and personal projects.
