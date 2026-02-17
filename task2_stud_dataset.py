import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Creating DataFrame
data = {
    'StudentID': [1,2,3,4,5,6],
    'Gender': ['Male','Female','Male','Female','Male','Female'],
    'StudyHours': [2,5,3,6,4,7],
    'Attendance': [65,85,70,90,75,95],
    'Marks': [45,78,55,88,60,92]
}

df = pd.DataFrame(data)

# 1. Bar Chart – Marks per Student
plt.figure()
plt.bar(df['StudentID'], df['Marks'])
plt.xlabel("Student ID")
plt.ylabel("Marks")
plt.title("Marks scored by Students")
plt.show()

# 2. Line Chart – Study Hours Trend
plt.figure()
plt.plot(df['StudentID'], df['StudyHours'])
plt.xlabel("Student ID")
plt.ylabel("Study Hours")
plt.title("Study Hours Trend")
plt.show()

# 3. Scatter Plot – Study Hours vs Marks
plt.figure()
plt.scatter(df['StudyHours'], df['Marks'])
plt.xlabel("Study Hours")
plt.ylabel("Marks")
plt.title("Study Hours vs Marks")
plt.show()

# 4. Box Plot – Gender-wise Marks
plt.figure()
sns.boxplot(x='Gender', y='Marks', data=df)
plt.title("Gender-wise Marks Distribution")
plt.show()

# 5. Attendance vs Marks
plt.figure()
plt.scatter(df['Attendance'], df['Marks'])
plt.xlabel("Attendance %")
plt.ylabel("Marks")
plt.title("Attendance vs Marks")
plt.show()