import numpy as np
import pandas as pd

marks = np.array([85, 90, 78, 95, 88])

print("Student Marks:", marks)

print("Shape:", marks.shape)

print("First Student Mark:", marks[0])

print("First Three Marks:", marks[:3])

print("Total Marks:", np.sum(marks))

print("Average Marks:", np.mean(marks))

print("Maximum Marks:", np.max(marks))

print("Minimum Marks:", np.min(marks))
students = {
    'Name': ['Arun', 'Priya', 'Kavi', 'Ravi', 'Meena'],
    'Marks': [85, 90, 78, 95, 88],
    'Age': [18, 19, 18, 20, 19]
}

df = pd.DataFrame(students)

print("\nStudent Details:")
print(df)

print("\nFirst 3 Students:")
print(df.head(3))

print("\nAverage Marks:")
print(df['Marks'].mean())

print("\nHighest Marks:")
print(df['Marks'].max())
data = pd.read_csv('student-mat.csv', sep=';')

print("\nFirst 5 Students:")
print(data.head())

print("\nDataset Information:")
print(data.info())

print("\nDataset Shape:")
print(data.shape)
print("\nMissing Values:")
print(data.isnull().sum())

data = data.dropna()

print("\nAfter Cleaning:")
print(data.isnull().sum())

print("\nUpdated Dataset Shape:")
print(data.shape)
data['Average_Marks'] = (data['G1'] + data['G2'] + data['G3']) / 3

print("\nStudent Average Marks:")
print(data[['G1', 'G2', 'G3', 'Average_Marks']].head())

print("\nOverall Average:")
print(data['Average_Marks'].mean())
high_students = data[data['Average_Marks'] >= 15]

print("\nHigh Performing Students:")
print(high_students[['school', 'G1', 'G2', 'G3', 'Average_Marks']].head(10))
sorted_students = data.sort_values(
    by='Average_Marks',
    ascending=False
)

print("\nTop 10 Students:")
print(sorted_students[['school', 'G1', 'G2', 'G3', 'Average_Marks']].head(10))
print("\nAverage Marks by Gender:")

gender_result = data.groupby('sex')['Average_Marks'].mean()

print(gender_result)
print("\nAverage Marks by School:")

school_result = data.groupby('school')['Average_Marks'].mean()

print(school_result)
print("\nAverage Marks by Study Time:")

study_result = data.groupby('studytime')['Average_Marks'].mean()

print(study_result)
print("\nNumber of Students in Each School:")

print(data.groupby('school')['sex'].count())
print("\nQ1. Overall Average Final Marks:")
print(data['G3'].mean())
print("\nQ2. Average Marks by Gender:")
print(data.groupby('sex')['G3'].mean())
print("\nQ3. Students in Each School:")
print(data['school'].value_counts())
print("\nQ4. Students Scoring Above 15:")
print(len(data[data['G3'] > 15]))
print("\nQ5. Average Marks by Study Time:")
print(data.groupby('studytime')['G3'].mean())
data.to_csv('clean.csv', index=False)

print("\nCleaned dataset saved successfully!")