import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np

# 1. Load the datasets
# Load IQ data
df_iq = pd.read_csv('average-iq-by-country-2025.csv')

# Load country-continent mapping data from a reliable URL
url = 'https://gist.githubusercontent.com/stevewithington/20a69c0b6d2ff846ea5d35e5fc47f26c/raw/27341c33279f511573a0a51980344243621ac646/country-and-continent-codes-list-csv.csv'
df_continents = pd.read_csv(url)

# 2. Prepare and merge the data
# Prepare IQ data (focus on 2024)
df_iq_2024 = df_iq[['country', 'CountriesByIQ_AverageIQViaInternationalIQTest_avgIQ_2024']].copy()
df_iq_2024.columns = ['country', 'iq_2024']
df_iq_2024.dropna(subset=['iq_2024'], inplace=True)

# Prepare continent data
df_continents = df_continents[['Continent_Name', 'Country_Name']]
df_continents.columns = ['continent', 'country_official_name']

# Merge the two dataframes
# We merge on 'country' and 'country_official_name'. A left merge keeps all countries from our IQ list.
df_merged = pd.merge(df_iq_2024, df_continents, left_on='country', right_on='country_official_name', how='left')

# Manual correction for country names that didn't merge correctly
# This is a critical step to ensure data quality.
country_map = {
    'South Korea': 'Asia',
    'Russia': 'Europe',
    'Taiwan': 'Asia',
    'Vietnam': 'Asia',
    'Hong Kong': 'Asia',
    'Macau': 'Asia',
    'Palestine': 'Asia',
    'Czechia': 'Europe',
    'Eswatini': 'Africa',
    'United States': 'North America',
    'United Kingdom': 'Europe'
}

for country, continent in country_map.items():
    df_merged.loc[df_merged['country'] == country, 'continent'] = continent

# Fill any remaining missing continents with 'Other'
df_merged['continent'].fillna('Other', inplace=True)


# 3. Group by continent and calculate statistics
continent_stats = df_merged.groupby('continent')['iq_2024'].agg(['mean', 'median', 'std', 'min', 'max', 'count']).sort_values(by='mean', ascending=False)

# Remove 'Other' if it exists and has few entries
if 'Other' in continent_stats.index:
    continent_stats = continent_stats.drop('Other')


print("--- Thống kê IQ trung bình theo Châu lục (dữ liệu 2024) ---")
print(continent_stats)


# --- Visualizations ---
# 4. Bar chart of average IQ by continent
plt.figure(figsize=(10, 6))
sns.barplot(x=continent_stats.index, y='mean', data=continent_stats, palette='cividis')
plt.title('IQ trung bình theo từng Châu lục (2024)', fontsize=16)
plt.xlabel('Châu lục', fontsize=12)
plt.ylabel('IQ trung bình (2024)', fontsize=12)
plt.xticks(rotation=45, ha='right')
plt.tight_layout()
plt.savefig('average_iq_by_continent.png')
plt.clf()

# 5. Box plot of IQ distribution by continent
plt.figure(figsize=(12, 8))
order = continent_stats.index
sns.boxplot(x='continent', y='iq_2024', data=df_merged, order=order, palette='viridis')
sns.stripplot(x='continent', y='iq_2024', data=df_merged, order=order, color='black', alpha=0.3, jitter=True)
plt.title('Phân phối chỉ số IQ theo từng Châu lục (2024)', fontsize=16)
plt.xlabel('Châu lục', fontsize=12)
plt.ylabel('IQ (2024)', fontsize=12)
plt.xticks(rotation=45, ha='right')
plt.tight_layout()
plt.savefig('iq_distribution_by_continent_boxplot.png')
plt.clf()

print("\nĐã tạo các biểu đồ so sánh châu lục:")
print("- average_iq_by_continent.png")
print("- iq_distribution_by_continent_boxplot.png")