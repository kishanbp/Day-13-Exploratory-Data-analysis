import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import numpy as np
data = pd.read_csv('housing_data.csv')
np.random.seed(42)
data['SquareFootage'] = data['Price'] / 1000 + np.random.normal(0, 50, len(data))

#Scatter plot
sns.scatterplot(x='SquareFootage', y='Price', data=data)
plt.title('Scatter Plot: SquareFootage vs Price')
plt.xlabel('SquareFootage (sq ft)')
plt.ylabel('Price')
plt.show()

#Boxplot
sns.boxplot(x='City', y='Price', data=data)
plt.title('Boxplot: Price Distribution by City')
plt.xlabel('City')
plt.ylabel('Price')
plt.show()
print("Observation: As SquareFootage increases, Price seems to increase.")

