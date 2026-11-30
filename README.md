# Student Record and Academic Management System – Academic Performance Analytics Dashboard

Python project for importing, cleaning, analyzing and visualizing academic records with NumPy, Pandas, Matplotlib, Seaborn and Streamlit.

## Features
- Student dataset with marks, attendance, department, course and semester.
- Data inspection, missing-value handling, duplicate removal and 0–100 validation.
- NumPy mean, median, maximum, minimum and standard deviation.
- Pandas filtering, sorting, grouping, aggregation and grade calculation.
- Topper, class average, subject averages, grade distribution and support list.
- Bar chart, pie chart, histogram, scatter plot and heatmap.
- Interactive Streamlit dashboard with department filter and CSV download.

## Setup and run
Python 3.9 or later:
```bash
pip install -r requirements.txt
python analysis.py
streamlit run app.py
```
Open the local browser address shown by Streamlit.

## Dataset
`data/student_dataset.csv` is illustrative sample data created for this assignment. Replace it with authorized institutional data if provided. Do not publish private student records publicly.

## Grade scale
A+ 90–100, A 80–89, B 70–79, C 60–69, D 40–59, F below 40.

Update the author section with your name, PRN and division before submission.
