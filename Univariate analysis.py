import pandas as pd
import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt
from scipy.stats import skew, kurtosis
#dataset
np.random.seed(42)
data = pd.DataFrame({
    'Price': np.random.exponential(scale=300000, size=200),  # skewed numerical
    'City': np.random.choice(['New York', 'Los Angeles', 'Chicago', 'Houston'], size=200)})
data.to_csv('housing_data.csv', index=False)

#Plot histogram with KDE for Price
sns.histplot(data['Price'], kde=True, bins=30)
plt.title('Price Distribution with KDE')
plt.xlabel('Price')
plt.ylabel('Frequency')
plt.show()
#Calculate Skewness and Kurtosis
price_skew = skew(data['Price'])
price_kurt = kurtosis(data['Price'])
print(f"Price Skewness: {price_skew:.2f}")
print(f"Price Kurtosis: {price_kurt:.2f}")
#Count plot for City
sns.countplot(x='City', data=data)
plt.title('City Frequency')
plt.xlabel('City')
plt.ylabel('Count')
plt.show()
