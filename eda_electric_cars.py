import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load the dataset
df = pd.read_csv('ElectricCarData_Clean.csv')

# Data cleaning: Handle non-numeric values in FastCharge_KmH
df['FastCharge_KmH'] = pd.to_numeric(df['FastCharge_KmH'], errors='coerce')

# Basic information
print("Dataset Shape:", df.shape)
print("\nData Types:")
print(df.dtypes)
print("\nMissing Values:")
print(df.isnull().sum())

# Summary statistics for numerical columns
print("\nSummary Statistics:")
print(df.describe())

# Visualizations
# Set style
sns.set_style("whitegrid")

# Histograms for numerical columns
numerical_cols = ['AccelSec', 'TopSpeed_KmH', 'Range_Km', 'Efficiency_WhKm', 'FastCharge_KmH', 'Seats', 'PriceEuro']
df[numerical_cols].hist(bins=20, figsize=(15, 10))
plt.suptitle('Histograms of Numerical Columns')
plt.tight_layout()
plt.savefig('histograms.png')
plt.close()

# Box plots for numerical columns
plt.figure(figsize=(15, 10))
for i, col in enumerate(numerical_cols):
    plt.subplot(3, 3, i+1)
    sns.boxplot(y=df[col])
    plt.title(col)
plt.tight_layout()
plt.savefig('boxplots.png')
plt.close()

# Correlation heatmap
plt.figure(figsize=(10, 8))
corr = df[numerical_cols].corr()
sns.heatmap(corr, annot=True, cmap='coolwarm')
plt.title('Correlation Heatmap')
plt.savefig('correlation_heatmap.png')
plt.close()

# Categorical analysis
print("\nTop Brands:")
print(df['Brand'].value_counts().head(10))

print("\nBody Style Distribution:")
print(df['BodyStyle'].value_counts())

# Bar plot for Body Style
plt.figure(figsize=(10, 6))
df['BodyStyle'].value_counts().plot(kind='bar')
plt.title('Body Style Distribution')
plt.xlabel('Body Style')
plt.ylabel('Count')
plt.savefig('body_style_bar.png')
plt.close()

# Scatter plot: Range vs Price
plt.figure(figsize=(8, 6))
sns.scatterplot(data=df, x='Range_Km', y='PriceEuro', hue='PowerTrain')
plt.title('Range vs Price by PowerTrain')
plt.savefig('range_vs_price_scatter.png')
plt.close()
