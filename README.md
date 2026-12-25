# CogniStream
Developer Flow-State &amp; Cognitive Load Analytics – Data Analytics Internship Project at Infotact Solutions.

# 🧠 CogniStream – Developer Flow-State & Cognitive Load Analytics

**Internship Organization:** Infotact Solutions  
**Role:** Data Associate L1 Intern  
**Domain:** Data Analytics  
**Project Duration:** 1 Month  
**Technologies:** Python, Pandas, NumPy, Matplotlib, Seaborn, Plotly, Streamlit, Power BI

---

## 📌 1. Project Overview

CogniStream is a data analytics project designed to analyze developer activity, focus patterns, and workload indicators.

The project uses developer activity metrics such as coding hours, break duration, tasks completed, context switches, bug counts, and focus scores to explore patterns through data analysis and interactive visualizations.

## 🎯 2. Project Objectives

- Collect and understand developer activity data.
- Perform data cleaning and preprocessing.
- Conduct Exploratory Data Analysis (EDA).
- Analyze relationships between different activity metrics.
- Develop interactive dashboards.
- Present meaningful insights through visualizations.

---

# 📅 3. Weekly Project Progress

## 🟢 Week 1 – Project Setup and Data Understanding

### Objectives
- Understand the project requirements.
- Set up the Python development environment.
- Create the project directory structure.
- Prepare and load the initial dataset.
- Explore the dataset using Python.

### Tasks Completed

1. Project requirement analysis and planning.
2. Installed and configured Python and VS Code.
3. Created a Python virtual environment.
4. Installed essential Python libraries.
5. Created the CogniStream project folder structure.
6. Prepared the developer activity dataset in CSV format.
7. Loaded the dataset using Pandas.
8. Explored dataset records and column information.
9. Generated initial descriptive statistics.

### Tools Used
- Python
- VS Code
- Pandas
- NumPy
- Jupyter Notebook

### Week 1 Outcome

Successfully established the project environment, prepared the dataset, and completed the initial understanding and exploration of developer activity data.

---

## 🟢 Week 2 – Data Cleaning, EDA and Dashboard Development

### Objectives
- Clean and preprocess the dataset.
- Perform exploratory data analysis.
- Generate meaningful visualizations.
- Develop an interactive Streamlit dashboard.

### Tasks Completed

**1. Data Cleaning**
- Checked missing values.
- Identified duplicate records.
- Removed duplicate and incomplete records.
- Generated the cleaned dataset.
- Saved the output as `cleaned_developer_activity.csv`.

**2. Exploratory Data Analysis (EDA)**
- Calculated descriptive statistics.
- Analyzed focus score distribution.
- Explored relationships between numerical variables.
- Examined developer activity metrics.

**3. Data Visualization**

Generated the following visualizations:

- Focus Score Distribution Histogram.
- Correlation Heatmap.

**4. Streamlit Dashboard Development**

Developed an interactive dashboard containing:

- Dataset overview.
- Total records.
- Average focus score.
- Developer activity data preview.
- Focus score distribution.
- Correlation heatmap.

### Tools Used
- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Plotly
- Streamlit

### Week 2 Outcome

Successfully completed the initial data cleaning, exploratory analysis, visualization generation, and interactive Streamlit dashboard development.

---

## 📊 4. Dashboard Preview

### Focus Score Distribution

![Focus Score Distribution](screenshots/focus_distribution.png)

### Correlation Heatmap

![Correlation Heatmap](screenshots/correlation_heatmap.png)

---

## 📁 5. Project Folder Structure

```text
CogniStream/
│
├── dashboard/
│   └── app.py
│
├── dataset/
│   ├── developer_activity.csv
│   └── cleaned_developer_activity.csv
│
├── documentation/
│   └── week2_2_Report.md
│
├── screenshots/
│   ├── focus_distribution.png
│   └── correlation_heatmap.png
│
├── src/
│   └── main.py
│
├── requirements.txt
├── .gitignore
└── README.md
```

---

## ⚙️ 6. Installation and Execution

**Step 1: Clone the repository**

```bash
git clone https://github.com/shruti-jadhav2807/CogniStream.git
cd CogniStream
```

**Step 2: Create a virtual environment**

```bash
python -m venv .venv
```

**Step 3: Activate the environment (Windows)**

```powershell
.\.venv\Scripts\Activate.ps1
```

**Step 4: Install dependencies**

```bash
pip install -r requirements.txt
```

**Step 5: Run the Streamlit dashboard**

```bash
python -m streamlit run dashboard/app.py
```

Open your browser at:

`http://localhost:8501`

---

## 📂 7. Dataset Information

The project uses a synthetic demonstration dataset containing developer activity metrics.

**Dataset attributes:**
- Developer ID
- Date
- Coding Hours
- Break Minutes
- Tasks Completed
- Context Switches
- Bug Count
- Focus Score

*Note: The dataset is synthetic and is used only for educational and demonstration purposes. It does not represent actual employee records or validated cognitive-health measurements.*

---

## 🚀 8. Future Scope

- Advanced developer activity analytics.
- Predictive modelling.
- Additional dashboard filters and KPIs.
- Power BI dashboard integration.
- Automated data processing and reporting.

---

## 👩‍💻 9. Internship Details

**Organization:** Infotact Solutions  
**Internship Role:** Data Associate L1 Intern  
**Project Title:** CogniStream – Developer Flow-State & Cognitive Load Analytics  
**Domain:** Data Analytics

---

**Developed as part of the Infotact Solutions internship project.**
