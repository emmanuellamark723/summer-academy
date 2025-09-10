import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load the dataset
# Replace 'bribery_data.csv' with the path to your dataset
data = pd.read_csv('bribery_data.csv')

# Display the first few rows of the dataset
print(data.head())

# Example columns in the dataset:
# 'Amount', 'Department', 'City', 'State', 'Date'

# 1. Analyze which department receives the most bribes
department_bribes = data.groupby('Department')['Amount'].sum().sort_values(ascending=False)
print("Bribes by Department:\n", department_bribes)

# Plot the results
plt.figure(figsize=(10, 6))
department_bribes.plot(kind='bar', color='skyblue')
plt.title('Total Bribes by Department')
plt.xlabel('Department')
plt.ylabel('Total Bribe Amount')
plt.xticks(rotation=45)
plt.show()

# 2. Analyze bribes by city
city_bribes = data.groupby('City')['Amount'].sum().sort_values(ascending=False)
print("Bribes by City:\n", city_bribes)

# Plot the results
plt.figure(figsize=(10, 6))
city_bribes.head(10).plot(kind='bar', color='orange')  # Top 10 cities
plt.title('Top 10 Cities by Total Bribe Amount')
plt.xlabel('City')
plt.ylabel('Total Bribe Amount')
plt.xticks(rotation=45)
plt.show()

# 3. Analyze bribes over time
data['Date'] = pd.to_datetime(data['Date'])  # Ensure 'Date' is in datetime format
data['Year'] = data['Date'].dt.year

yearly_bribes = data.groupby('Year')['Amount'].sum()
print("Bribes by Year:\n", yearly_bribes)

# Plot the results
plt.figure(figsize=(10, 6))
yearly_bribes.plot(kind='line', marker='o', color='green')
plt.title('Total Bribes Over the Years')
plt.xlabel('Year')
plt.ylabel('Total Bribe Amount')
plt.grid()
plt.show()
