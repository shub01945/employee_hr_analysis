# employee_hr_analysis
analysis done for the given data set and get the insights from it 
Project: HR Analytics – Why Are Employees Leaving?
Scenario
You are a Data Analyst at ABC Company.

The HR department has asked you to analyze employee data to answer these questions:
- Which department has the highest attrition?
- Are highly paid employees leaving?
- Does remote work affect attrition?
- Does job satisfaction influence resignations?
- Which employees deserve promotion based on performance?
- Which departments should HR focus on?
Your goal is to create a report with insights and recommendations.
Phase 1 – Data Cleaning
Don't jump to visualization immediately.

Find and fix:
- Remove unwanted columns (Unnamed: 13, Unnamed: 14)
- Check missing values
- Check duplicate rows
- Correct data types
- Convert Joining_Date to datetime
- Rename columns if necessary
- Check impossible values (negative salary, age > 100, etc.)
Phase 2 – Exploratory Data Analysis (EDA)
Answer each question using Pandas.
Employee Distribution
- Total employees
- Male vs Female
- Employees in each department
- Employees in each job role
Age Analysis
Find
- Average age
- Youngest employee
- Oldest employee
- Age distribution
Questions
- Which age group has maximum employees?
- Does age affect attrition?
Salary Analysis
Find
- Highest salary
- Lowest salary
- Average salary
- Median salary
Questions
- Highest paying department?
- Lowest paying department?
- Average salary by job role?
- Salary by gender?
Department Analysis
Questions
- Largest department
- Smallest department
- Department with highest average salary
- Department with highest performance
- Department with highest attrition
Performance Analysis
Questions
- Average performance score
- Top 10 employees
- Bottom 10 employees
- Performance by department
- Performance by experience
Job Satisfaction Analysis
Questions
- Average satisfaction
- Satisfaction by department
- Satisfaction by gender
- Satisfaction vs Attrition
- Satisfaction vs Performance
Experience Analysis
Questions
- Average experience
- Most experienced employee
- Experience by department
- Experience vs Salary
- Experience vs Performance
Remote Work Analysis
Questions
- How many work remotely?
- Remote vs Office employees
- Remote employees salary
- Remote employee performance
- Remote employee attrition
Work Hours Analysis
Questions
- Average work hours
- Department with longest work hours
- Does working longer increase performance?
- Does longer work increase attrition?
Attrition Analysis (Most Important)
This is the main business problem.

Questions
- Overall attrition rate
- Attrition by department
- Attrition by gender
- Attrition by age
- Attrition by salary
- Attrition by job satisfaction
- Attrition by remote work
- Attrition by experience
Finally answer
Why are employees leaving?

Support your answer with data.
Phase 3 – Visualizations
Use Matplotlib.

Create at least:
- Department count (Bar Chart)
- Gender distribution (Pie Chart)
- Salary distribution (Histogram)
- Salary by Department (Bar)
- Performance by Department
- Attrition by Department
- Job Satisfaction Distribution
- Age Distribution
- Remote Work Distribution
- Experience Distribution
- Salary vs Experience (Scatter Plot)
- Performance vs Salary (Scatter Plot)
Phase 4 – Business Insights
Write insights like a real analyst.

Example:
- Sales department has the highest attrition.
- Employees with satisfaction below 3 are much more likely to leave.
- IT employees receive the highest salaries.
- Marketing has the youngest workforce.
- Employees working overtime have slightly higher attrition.
Phase 5 – Recommendations
Don't just analyze—suggest actions.

Example:
- Improve job satisfaction in Sales.
- Review salaries in HR.
- Reward high-performing employees.
- Conduct exit interviews in departments with high attrition.
- Increase employee engagement programs.
Bonus Challenges (Use NumPy & Pandas)
Try solving these without looking up solutions:
- Top 5 highest-paid employees
- Top performer in every department
- Department with the maximum average salary
- Correlation matrix for numerical columns
- Create age groups (20–30, 31–40, 41–50...)
- Categorize salary into Low, Medium, High
- Find employees eligible for promotion (e.g., Performance ≥ 4.5 and Experience ≥ 5 years)
- Predict which employees are at high risk of leaving using simple rules (high attrition risk if satisfaction < 3 and performance > 4 but salary below average)
Final Deliverables
Treat this like a portfolio project. By the end, you should have:
1. A well-commented Jupyter Notebook.
2. A cleaned CSV file.
3. 10–15 meaningful visualizations.
4. A concise report summarizing findings and recommendations.
5. A GitHub repository with a clear README explaining the project, dataset, analysis process, key insights, and business recommendations.
