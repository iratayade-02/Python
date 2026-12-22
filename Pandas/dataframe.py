# 1. dataframe.
import pandas as pd
df = pd.DataFrame([28, 46, 64, 82])
print (df)

# Naming the column of the dataframe
df = pd.DataFrame([28, 46, 64, 82], columns=['Age'])
print (df)

print (type(df))

#Example of creating a DataFrame from a dictionary
 
Student_Information = {
    'Name': ['Alice', 'Bob', 'Charlie', 'David'],
    'Age': [28, 46, 64, 82],
    'City': ['New York', 'London', 'Tokyo', 'Paris'],
    'Roll Number': [101, 102, 103, 104],
    'Grade': ['A', 'B', 'A', 'C'],
}
df = pd.DataFrame(Student_Information)
print (df)

print (type(df))


# basic understanding of dataframe

df.head(2) # Display the first 2 rows of the DataFrame
print (df.head(2))

df.tail(2) # Display the last 2 rows of the DataFrame
print(df.tail(2))

df.shape # Display the shape of the DataFrame (rows, columns)
print (df.shape)

df.columns # Display the column names of the DataFrame
print(df.columns)

df.rename(columns={'Name': 'Student Name', 'Age': 'Student Age'} , inplace=True) # Rename columns in the DataFrame
print(df.rename(columns={'Name': 'Student Name', 'Age': 'Student Age'} , inplace=True)) 

df.info() # Display information about the DataFrame, including data types and non-null counts
print(df.info())

df.describe() # Display summary statistics of the DataFrame
print(df.describe())

df.to_csv('test.csv') # Save the DataFrame to a CSV file named 'test.csv'
print(df.to_csv('test.csv', index=False)) # Save the DataFrame to a CSV file without the index column)





