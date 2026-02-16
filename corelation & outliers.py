import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
data = pd.read_csv('housing_data.csv')

num_data = data.select_dtypes(include='number')
sns.heatmap(num_data.corr(), annot=True, cmap='coolwarm', vmin=-1, vmax=1)
plt.title('Correlation Matrix')
plt.show()
corr = num_data.corr()
high_corr = [(i, j, corr.loc[i,j]) for i in corr for j in corr if i < j and abs(corr.loc[i,j]) > 0.8]
print("Highly correlated pairs (>0.8):", high_corr)

# Boxplot & IQR for Price outliers
sns.boxplot(x=num_data['Price'])
plt.title('Price Boxplot for Outliers')
plt.show()

Q1, Q3 = num_data['Price'].quantile([0.25,0.75])
IQR = Q3 - Q1
outliers = num_data[(num_data['Price'] < Q1 - 1.5*IQR) | (num_data['Price'] > Q3 + 1.5*IQR)]
print(f"Outliers detected in Price: {len(outliers)}")
