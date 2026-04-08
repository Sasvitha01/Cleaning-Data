import pandas as pd
data = pd.DataFrame({
    'Name': ['Arun','Bala','Arun','Kumar',None],
    'Age': [25, None, 25, 30, 22],
    'Salary': [20000, 30000, 20000, None, 25000]
})
print("ORIGINAL DATA:")
print(data)
print("\nMissing Values:")
print(data.isnull().sum())
data['Age'].fillna(data['Age'].mean(), inplace=True)
data['Salary'].fillna(data['Salary'].mean(), inplace=True)
data = data.drop_duplicates()
print("\nCLEANED DATA:")
print(data)