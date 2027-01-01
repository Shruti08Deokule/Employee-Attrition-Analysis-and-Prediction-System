# Employee Attrition Analytics & Prediction Project

This project provides an end-to-end data pipeline to analyze, visualize, and predict employee attrition using HR data. It includes data preprocessing, database analysis, machine learning predictive models, and an interactive dashboard.

## Folder Directory Structure
```
employee_attrition_deliverables/
├── README.md                          # Project execution instructions
├── summary_of_findings.md             # Business findings and actionable recommendations
├── app.py                             # Interactive Streamlit Dashboard
├── data/
│   ├── WA_Fn-UseC_-HR-Employee-Attrition.csv # Original Dataset
│   └── cleaned_employee_attrition.csv # Preprocessed Dataset with engineered features
├── sql/
│   └── attrition_analysis.sql         # File with 10 analytical PostgreSQL/SQLite queries
├── charts/                            # Exploratory visual analysis charts (PNG format)
│   ├── attrition_pie.png
│   ├── dept_attrition.png
│   ├── correlation.png
│   └── ...
└── models_and_evaluation/
    ├── model_evaluation.csv           # Champion vs. Benchmark model performance metrics
    ├── sample_prediction.txt          # ML profile prediction evaluation logging
    └── champion_model.pkl             # Serialized trained Logistic Regression pipeline
```

## Execution Instructions

### 1. Set Up Environment
Ensure Python 3.10+ is installed on your local machine, and install dependencies:
```bash
pip install pandas numpy matplotlib seaborn scikit-learn streamlit joblib
```

### 2. Run the Interactive Streamlit Dashboard
Launch the live visualization and risk assessment dashboard from the project directory:
```bash
streamlit run app.py
```

### 3. Review SQL Scripts
The analytical query suite inside `sql/attrition_analysis.sql` can be run against any standard PostgreSQL or SQLite instance containing the preloaded table.
