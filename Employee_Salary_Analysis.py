import pandas as pd


data = {
    "Employee": ["Arun", "Divya", "Kiran", "Meena"],
    "Department": ["IT", "HR", "IT", "Finance"],
    "Salary": [45000, 38000, 52000, 41000]
}


df = pd.DataFrame(data)

print("Employee Data:")
print(df)


print("\nHighest Salary:", df["Salary"].max())


high_salary = df[df["Salary"] > 40000]

print("\nEmployees earning more than 40000:")
print(high_salary)


high_salary.to_csv("high_salary_employees.csv", index=False)

print("\nCSV file saved!")