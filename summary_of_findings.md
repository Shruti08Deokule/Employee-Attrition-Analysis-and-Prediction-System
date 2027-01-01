# HR Attrition Analysis: Summary of Findings & Recommendations

## 1. Key Business Findings
- **Overall Turnover**: The base employee attrition rate stands at **16.1%**, indicating a notable loss of human capital.
- **Top Attrition Triggers**:
  1. **OverTime**: Employees working overtime have an attrition rate **nearly 3x higher** than non-overtime staff. Statistical significance confirmed via Chi-Square testing ($p < 0.01$).
  2. **Compensation**: Low monthly income limits are strongly linked to turnover. Employees with low salary bands are much more sensitive to exit triggers.
  3. **Tenure & Promotion**: A clear gap exists for employees stagnating without promotions for 3 or more years, pointing to a lack of perceived career progression.
  4. **Roles**: Sales and Research roles exhibit higher volatility compared to general administration.

## 2. Machine Learning Pipeline
- **Champion Model**: A balanced **Logistic Regression** pipeline outperformed Random Forest on generalization capability.
- **Performance**: Achieved cross-validated ROC-AUC of **83.8%** and a **66% recall rate** on identifying at-risk employees, providing strong decision-support tools.

## 3. Actionable Business Recommendations
1. **Overtime Audits**: Implement monitoring on overtime thresholds. Restructure workloads or hire auxiliary staff to mitigate burnout in intensive engineering and sales groups.
2. **Salary Level Benchmarking**: Conduct compensation reviews for employees in lower-income brackets, ensuring pay is market-aligned to prevent voluntary exit.
3. **Structured Career Pathways**: Review profiles marked by a 'Promotion Gap' of 3+ years to establish clear promotion horizons or horizontal skill-development paths.
