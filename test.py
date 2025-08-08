import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load the dataset
df = pd.read_csv('average-iq-by-country-2025.csv')

# Display the first few rows
print("### First 5 rows of the dataset:")
print(df.head())

# Get information about the dataset
print("\n### Dataset Information:")
df.info()

# Get descriptive statistics
print("\n### Descriptive Statistics:")
print(df.describe())

# Check for missing values
print("\n### Missing Values Count:")
print(df.isnull().sum())

# --- Data Cleaning ---
# Let's rename the columns for easier access.
df.columns = [
    'flagCode',
    'country',
    'avgIQ_2024',
    'avgIQ_2019',
    'testOrEstimate_2019',
    'ICI2017Score',
    'ICI2017Grade'
]

# The last column seems to have a different name in the file snippet. Let's check the columns again after renaming.
# The snippet shows a column at the end with a different name. Let's investigate the last few columns.
# It seems there is an unnamed column. Let's look at the original columns again.
df_original_columns = pd.read_csv('average-iq-by-country-2025.csv')
print("\n### Original Columns:")
print(df_original_columns.columns)

# It seems the last column is unnamed and contains some values. Let's see what it is.
# Okay, let's stick with the columns from the file info.
# The user provided a file with these columns:
# "flagCode","country","CountriesByIQ_AverageIQViaInternationalIQTest_avgIQ_2024","CountriesByIQ_AverageIQViaLynnBecker_avgIQ_2019",
# "CountriesByIQ_LynnBeckerDataSource_testOrEstimate_2019","CountriesByIQ_ICI2017Score","CountriesByIQ_ICI2017Grade"
# The last column seems to have a different name in the file snippet. Let's look at the head again with the new names.
print("\n### First 5 rows with new column names:")
print(df.head())

# --- Visualizations ---

# Set the style for the plots
sns.set_style("whitegrid")

# 1. Distribution of Average IQ Scores (2024)
plt.figure(figsize=(10, 6))
sns.histplot(df['avgIQ_2024'].dropna(), kde=True, bins=20)
plt.title('Distribution of Average IQ Scores (2024)')
plt.xlabel('Average IQ (2024)')
plt.ylabel('Frequency')
plt.savefig('iq_distribution_2024.png')
plt.clf()

# 2. Top 20 Countries by Average IQ (2024)
top_20_iq = df.sort_values(by='avgIQ_2024', ascending=False).head(20)
plt.figure(figsize=(12, 8))
sns.barplot(x='avgIQ_2024', y='country', data=top_20_iq, palette='viridis')
plt.title('Top 20 Countries by Average IQ (2024)')
plt.xlabel('Average IQ (2024)')
plt.ylabel('Country')
plt.savefig('top_20_countries_by_iq.png')
plt.clf()

# 3. Scatter plot: 2024 IQ vs 2019 IQ
plt.figure(figsize=(10, 6))
sns.scatterplot(x='avgIQ_2019', y='avgIQ_2024', data=df)
plt.title('Average IQ 2024 vs. Average IQ 2019')
plt.xlabel('Average IQ (Lynn & Becker, 2019)')
plt.ylabel('Average IQ (International IQ Test, 2024)')
plt.savefig('iq_2024_vs_2019_scatter.png')
plt.clf()

# 4. Box plot of IQ scores by Test or Estimate
plt.figure(figsize=(8, 6))
sns.boxplot(x='testOrEstimate_2019', y='avgIQ_2019', data=df)
plt.title('Distribution of 2019 IQ Scores by Data Source (Test vs. Estimate)')
plt.xlabel('Data Source (2019)')
plt.ylabel('Average IQ (2019)')
plt.savefig('iq_by_source_boxplot.png')
plt.clf()

print("\nEDA complete. Generated plots: iq_distribution_2024.png, top_20_countries_by_iq.png, iq_2024_vs_2019_scatter.png, iq_by_source_boxplot.png")