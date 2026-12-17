
import pandas as pd
from sklearn.preprocessing import LabelEncoder, MinMaxScaler

# Create dataset
data = {
    'Name': ['Amit', 'Riya', 'Rahul', 'Neha', 'John'],
    'Age': [20, 21, None, 23, 22],
    'Marks': [85, 90, 75, None, 80],
    'Gender': ['Male', 'Female', 'Male', 'Female', 'Male']
}

df = pd.DataFrame(data)

print("Original Data:")
print(df)

# Handle missing values
df['Age'] = df['Age'].fillna(df['Age'].mean())
df['Marks'] = df['Marks'].fillna(df['Marks'].mean())

# Encode categorical data
le = LabelEncoder()
df['Gender'] = le.fit_transform(df['Gender'])

# Normalize numerical data
scaler = MinMaxScaler()
df[['Age', 'Marks']] = scaler.fit_transform(
    df[['Age', 'Marks']]
)

print("\nPreprocessed Data:")
print(df)
