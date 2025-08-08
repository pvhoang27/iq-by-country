import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load the dataset
df = pd.read_csv('average-iq-by-country-2025.csv')

# Display the first few rows of the dataframe
print("### First 5 rows of the data:")
print(df.head())

# Display a concise summary of the dataframe
print("\n### Dataframe Info:")
df.info()

# Display summary statistics
print("\n### Descriptive Statistics:")
print(df.describe())

# Check for missing values
print("\n### Missing Values:")
print(df.isnull().sum())

# Set the style for the plots
sns.set(style="whitegrid")

# Create a figure for the histograms
plt.figure(figsize=(14, 6))

# Histogram for 2024 IQ data
plt.subplot(1, 2, 1)
sns.histplot(df['CountriesByIQ_AverageIQViaInternationalIQTest_avgIQ_2024'].dropna(), kde=True, bins=20)
plt.title('Distribution of Average IQ 2024')
plt.xlabel('Average IQ')
plt.ylabel('Frequency')

# Histogram for 2019 IQ data
plt.subplot(1, 2, 2)
sns.histplot(df['CountriesByIQ_AverageIQViaLynnBecker_avgIQ_2019'], kde=True, bins=20, color='skyblue')
plt.title('Distribution of Average IQ 2019')
plt.xlabel('Average IQ')
plt.ylabel('Frequency')

plt.tight_layout()
plt.savefig('iq_distributions.png')
plt.clf()

# Top 10 countries with highest IQ (2019)
top_10_highest = df.sort_values(by='CountriesByIQ_AverageIQViaLynnBecker_avgIQ_2019', ascending=False).head(10)
plt.figure(figsize=(12, 6))
sns.barplot(x='CountriesByIQ_AverageIQViaLynnBecker_avgIQ_2019', y='country', data=top_10_highest, palette='viridis')
plt.title('Top 10 Countries by Average IQ (2019)')
plt.xlabel('Average IQ')
plt.ylabel('Country')
plt.savefig('top_10_highest_iq.png')
plt.clf()

# Top 10 countries with lowest IQ (2019)
top_10_lowest = df.sort_values(by='CountriesByIQ_AverageIQViaLynnBecker_avgIQ_2019', ascending=True).head(10)
plt.figure(figsize=(12, 6))
sns.barplot(x='CountriesByIQ_AverageIQViaLynnBecker_avgIQ_2019', y='country', data=top_10_lowest, palette='rocket')
plt.title('Top 10 Countries by Lowest Average IQ (2019)')
plt.xlabel('Average IQ')
plt.ylabel('Country')
plt.savefig('top_10_lowest_iq.png')
plt.clf()

# Scatter plot to compare the two IQ measurements
plt.figure(figsize=(10, 6))
sns.scatterplot(x='CountriesByIQ_AverageIQViaLynnBecker_avgIQ_2019', y='CountriesByIQ_AverageIQViaInternationalIQTest_avgIQ_2024', data=df)
plt.title('Comparison of Average IQ Measurements (2019 vs 2024)')
plt.xlabel('Average IQ 2019 (Lynn & Becker)')
plt.ylabel('Average IQ 2024 (International IQ Test)')
plt.savefig('iq_comparison_scatter.png')
plt.clf()

# Correlation heatmap
# We need to select only numeric columns for correlation
numeric_cols = df.select_dtypes(include=['float64', 'int64'])
correlation_matrix = numeric_cols.corr()

plt.figure(figsize=(10, 8))
sns.heatmap(correlation_matrix, annot=True, cmap='coolwarm', fmt=".2f")
plt.title('Correlation Matrix of Numeric Columns')
plt.savefig('correlation_heatmap.png')
plt.clf()