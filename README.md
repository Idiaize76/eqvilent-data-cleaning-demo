# Eqvilent Data Cleaning Demo

A simple **Python data-cleaning and summarization script** built with **Pandas** and **NumPy**.  
This project demonstrates how to handle missing data, compute new features, and export cleaned results in `.csv` and `.xlsx` formats.

---

## 📊 Project Overview
The dataset simulates daily trading data for multiple stocks.  
The script performs the following:
1. Creates a sample dataset (`AAPL`, `GOOG`, `MSFT`).
2. Handles missing price and volume data.
3. Calculates daily value traded (`Price × Volume`).
4. Summarizes the results by stock.
5. Exports final cleaned results to:
   - `cleaned_summary_YYYYMMDD_HHMMSS.csv`
   - `cleaned_summary_YYYYMMDD_HHMMSS.xlsx`

---

## 🧠 Skills Demonstrated
- Python scripting
- Pandas & NumPy data manipulation
- Data cleaning and aggregation
- Exporting to multiple formats
- File automation and reproducibility

---

## 🧰 Tools
- Python 3.13
- Pandas
- NumPy
- OpenPyXL (for Excel export)

---

## 🧾 Example Output
| Stock | Price | Volume | Value_Traded |
|-------|--------|---------|---------------|
| AAPL | 188.20 | 5600 | 1,054,340 |
| GOOG | 201.57 | 4600 | 920,595 |
| MSFT | 413.75 | 6050 | 2,505,025 |

---

## 📂 Files in Repository
- `eqvilent_data_clean_test.py` – main Python script  
- `cleaned_summary_20251021_140232.csv` – cleaned summary (CSV)  
- `cleaned_summary_20251021_140232.xlsx` – cleaned summary (Excel)

---

## 💡 How to Run
1.python eqvilent_data_clean_test.py
Run the script:

python eqvilent_data_clean_test.py

