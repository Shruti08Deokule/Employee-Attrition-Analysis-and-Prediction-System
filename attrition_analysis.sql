-- 1 Total employees
SELECT COUNT(*) AS total FROM emp;

-- 2 Count by department
SELECT "Department", COUNT(*) AS n FROM emp GROUP BY "Department";

-- 3 Average income by department
SELECT "Department", ROUND(AVG("MonthlyIncome"),2) AS avg_income FROM emp GROUP BY "Department";

-- 4 Second highest distinct income
SELECT DISTINCT "MonthlyIncome" FROM emp ORDER BY "MonthlyIncome" DESC LIMIT 1 OFFSET 1;

-- 5 Top 5 by income
SELECT "EmployeeNumber", "Department", "JobRole", "MonthlyIncome" FROM emp ORDER BY "MonthlyIncome" DESC, "EmployeeNumber" LIMIT 5;

-- 6 Attrition percentage by department
SELECT "Department", ROUND(100.0*AVG(CASE WHEN "Attrition"='Yes' THEN 1.0 ELSE 0 END),2) AS attrition_pct FROM emp GROUP BY "Department";

-- 7 Employees working overtime
SELECT "EmployeeNumber", "Department", "JobRole" FROM emp WHERE "OverTime"='Yes';

-- 8 Average experience by job role
SELECT "JobRole", ROUND(AVG("TotalWorkingYears"),2) AS avg_years FROM emp GROUP BY "JobRole";

-- 9 Department with highest attrition rate
SELECT "Department", ROUND(100.0*AVG(CASE WHEN "Attrition"='Yes' THEN 1.0 ELSE 0 END),2) AS attrition_pct FROM emp GROUP BY "Department" ORDER BY attrition_pct DESC LIMIT 1;

-- 10 No promotion for 3+ years
SELECT "EmployeeNumber", "Department", "JobRole", "YearsSinceLastPromotion" FROM emp WHERE "YearsSinceLastPromotion">=3;
