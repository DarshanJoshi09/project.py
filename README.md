# Data Analysis & Visualization Program

A menu-driven Python command-line application built using `pandas` and `matplotlib` to load, clean, analyze, and visualize CSV datasets.

---

## Features

1. **Load Dataset:** Load any CSV file into a pandas DataFrame.
2. **Explore Data:** View first 5 rows, last 5 rows, column names, data types, and dataset summary info.
3. **Perform DataFrame Operations:** Sort dataset values and filter rows based on column conditions.
4. **Handle Missing Data:** Detect missing rows, fill null values with column mean, drop missing rows, or replace with a custom value.
5. **Generate Descriptive Statistics:** Generate statistical summaries (`count`, `mean`, `std`, `min`, `max`, percentiles).
6. **Data Visualization:** Create 6 types of charts:
   - Bar Plot
   - Line Plot
   - Scatter Plot
   - Pie Chart
   - Histogram
   - Stack Plot
7. **Save Visualization:** Export the generated chart directly as an image file (e.g., `.png`).

---

## Requirements & Installation

Make sure Python is installed, then install the required libraries:

```bash
pip install pandas matplotlib
```

---

## How to Run

1. Place your CSV dataset (e.g., `data/sales_data.csv`) inside the project folder.
2. Run the Python script in your terminal:

```bash
python main.py
```

---

## Program Output Screenshots

*(Replace the image filenames below with the actual screenshot filenames in your folder)*

### 1. Main Menu, Load Dataset & Explore Data
![Main Menu and Explore Data](screenshot_1.png)

### 2. Data Exploration Output & Missing Data Check
![Explore Output and Handle Missing Data](screenshot_2.png)

### 3. Scatter Plot Visualization & Save Plot
![Scatter Plot and Save Visualization](screenshot_3.png)

### 4. Program Exit
![Program Exit](screenshot_4.png)

---

## AI Usage Disclosure

In accordance with academic integrity guidelines, AI assistance was used transparently during the development of this project for the following specific parts:

- **Menu Structure & Formatting:** Structuring the `while True` console menu loop and aligning console separator borders to match the required output format.
- **Matplotlib Figure Saving Fix:** Adding `chart = plt.figure()` and `chart.savefig(fname)` so that generated plots save properly as `.png` files without turning blank after `plt.show()` closes.
- **Documentation:** Structuring and formatting this `README.md` file.

All core `pandas` operations, dataset testing, and final code verification were reviewed, understood, and tested manually.

