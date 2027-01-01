import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import joblib
from pathlib import Path

# 1. Page Configuration
st.set_page_config(
    page_title="HR Attrition Analytics & Prediction",
    layout="wide",
    initial_sidebar_state="expanded"
)

# 2. Load Data and Model
@st.cache_data
def load_data():
    # Load the cleaned dataset
    return pd.read_csv("data/cleaned_employee_attrition.csv")

@st.cache_resource
def load_model():
    # Load the trained ML pipeline
    return joblib.load("outputs/models/champion_model.pkl")

try:
    df = load_data()
    model = load_model()
except Exception as e:
    st.error(f"Error loading resources: {e}")
    st.stop()

# Helper for adding features to a single sample
def add_features(d):
    d = d.copy()
    d["SalaryBand"] = pd.cut(d["MonthlyIncome"], [0, 3000, 7000, 12000, np.inf],
                             labels=["Low", "Mid", "High", "VeryHigh"]).astype(str)
    d["ExperienceLevel"] = pd.cut(d["TotalWorkingYears"], [-1, 3, 10, 20, np.inf],
                                  labels=["Entry", "Mid", "Senior", "Veteran"]).astype(str)
    d["PromotionGapFlag"] = (d["YearsSinceLastPromotion"] >= 3).astype(int)
    d["TenureRatio"] = d["YearsAtCompany"] / (d["TotalWorkingYears" ] + 1)
    return d

# 3. Sidebar Navigation & Predictor Input
st.sidebar.title("🎯 HR Command Center")
page = st.sidebar.radio("Navigation", ["Dashboard & Analytics", "Attrition Predictor"])

if page == "Dashboard & Analytics":
    st.title("📈 Employee Attrition Analytics Dashboard")
    st.markdown("### Key Performance Indicators (KPIs)")
    
    # KPIs
    total_emp = len(df)
    attrition_rate = (df["AttritionFlag"].mean() * 100)
    avg_income = df["MonthlyIncome"].mean()
    
    c1, c2, c3 = st.columns(3)
    c1.metric("Total Employees", f"{total_emp:,}")
    c2.metric("Attrition Rate", f"{attrition_rate:.1f}%")
    c3.metric("Avg Monthly Income", f"${avg_income:,.2f}")
    
    st.markdown("---")
    st.markdown("### Key Visualizations")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("#### Attrition Distribution")
        fig1, ax1 = plt.subplots()
        df["Attrition"].value_counts().plot.pie(autopct="%.1f%%", ax=ax1, colors=["#1f77b4", "#ff7f0e"], ylabel="")
        st.pyplot(fig1)
        
    with col2:
        st.markdown("#### Department Attrition Rate")
        fig2, ax2 = plt.subplots()
        (df.groupby("Department")["AttritionFlag"].mean()*100).plot.bar(ax=ax2, color="#d62728")
        ax2.set_ylabel("Attrition Percentage (%)")
        st.pyplot(fig2)
        
    col3, col4 = st.columns(2)
    with col3:
        st.markdown("#### Monthly Income Distribution")
        fig3, ax3 = plt.subplots()
        sns.histplot(df["MonthlyIncome"], bins=30, kde=True, ax=ax3, color="#2ca02c")
        st.pyplot(fig3)
        
    with col4:
        st.markdown("#### Impact of Overtime")
        fig4, ax4 = plt.subplots()
        sns.barplot(data=df, x="OverTime", y="AttritionFlag", ax=ax4, errorbar=None, palette="Set2")
        ax4.set_ylabel("Attrition Probability")
        st.pyplot(fig4)

else:
    st.title("🔮 Predictive HR Decision Engine")
    st.write("Assess retention risks for individual profiles in real-time.")
    
    # Dynamic Profile Form
    st.markdown("### Employee Profile Inputs")
    
    col1, col2, col3 = st.columns(3)
    with col1:
        age = st.slider("Age", 18, 65, 28)
        dept = st.selectbox("Department", ["Sales", "Research & Development", "Human Resources"])
        job_role = st.selectbox("Job Role", df["JobRole"].unique())
        income = st.number_input("Monthly Income ($)", min_value=1000, max_value=50000, value=5000)
        
    with col2:
        total_years = st.slider("Total Working Years", 0, 40, 5)
        years_at_company = st.slider("Years At Company", 0, 40, 3)
        years_current_role = st.slider("Years In Current Role", 0, 20, 2)
        years_manager = st.slider("Years With Current Manager", 0, 20, 2)
        
    with col3:
        job_sat = st.slider("Job Satisfaction", 1, 4, 2)
        work_life = st.slider("Work Life Balance", 1, 4, 2)
        promotion = st.slider("Years Since Last Promotion", 0, 15, 3)
        overtime = st.selectbox("Overtime", ["Yes", "No"])

    # Build base prediction row matching exact features from clean dataframe
    if st.button("Run Attrition Assessment"):
        # Fill other columns with their corresponding medians/modes
        input_dict = {col: (df[col].median() if df[col].dtype != 'object' else df[col].mode()[0]) for col in df.columns}
        
        # Update key characteristics
        input_dict.update({
            "Age": age,
            "Department": dept,
            "JobRole": job_role,
            "MonthlyIncome": income,
            "TotalWorkingYears": total_years,
            "YearsAtCompany": years_at_company,
            "YearsInCurrentRole": years_current_role,
            "YearsWithCurrManager": years_manager,
            "JobSatisfaction": job_sat,
            "WorkLifeBalance": work_life,
            "YearsSinceLastPromotion": promotion,
            "OverTime": overtime
        })
        
        input_df = pd.DataFrame([input_dict])
        processed_df = add_features(input_df)
        
        # Drop targets & IDs
        test_sample = processed_df.drop(columns=["Attrition", "AttritionFlag", "EmployeeNumber"], errors="ignore")
        
        # Generate Predictions
        prob = model.predict_proba(test_sample)[0, 1]
        pred_label = "Yes" if prob >= 0.5 else "No"
        
        st.markdown("---")
        st.markdown("### Prediction Results")
        
        r_col1, r_col2 = st.columns(2)
        r_col1.metric("Likelihood to Leave (Attrition)", pred_label)
        r_col2.metric("Calculated Attrition Risk", f"{prob*100:.1f}%")
        
        # Highlight Key Triggers
        st.markdown("#### Risk Factor Matrix")
        warnings = []
        if overtime == "Yes":
            warnings.append("⚠️ **Overtime Status Active**: Working overtime strongly triggers attrition in our classification models.")
        if job_sat <= 2:
            warnings.append("⚠️ **Low Job Satisfaction**: Indicated ratings <= 2 decrease organizational stickiness.")
        if promotion >= 3:
            warnings.append("⚠️ **Promotion Stagnation**: Outstanding promotions beyond 3 years increase turnover risks.")
        if income < 3000:
            warnings.append("⚠️ **Below Average Pay scale**: Income within the lower tier tier contributes directly to voluntary departure.")
            
        if warnings:
            for w in warnings:
                st.warning(w)
        else:
            st.success("✅ Profile metrics look exceptionally healthy with low overall retention risk!")
