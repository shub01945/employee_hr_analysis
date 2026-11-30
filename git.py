import pandas as pd 
import numpy as np
df=pd.read_csv("C:/Users/KT/Desktop/gittest/employee_hr_analysis.csv")
df=df.drop_duplicates()
df.drop(columns=["Unnamed: 13","Unnamed: 14"],inplace=True)
print(df.duplicated().sum())
df["Department"]=df["Department"].fillna(df["Department"].mode()[0])
df=df.fillna({
    "Experience_Years":df["Experience_Years"].median(),
    "Salary":df["Salary"].mean(),
    "Job_Satisfaction":df["Job_Satisfaction"].median(),
    "Remote_Work":df["Remote_Work"].mode()[0],
})
print(df.isnull().sum())
df.to_csv("cleaned_csv.csv",index=False)
