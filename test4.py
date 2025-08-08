import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# 1. Manual Country-to-Continent Mapping
# Created based on the unique country list from the previous step.
continent_map = {
    # Asia
    'Bahrain': 'Asia', 'Bangladesh': 'Asia', 'Brunei': 'Asia', 'Cambodia': 'Asia',
    'China': 'Asia', 'Hong Kong': 'Asia', 'India': 'Asia', 'Indonesia': 'Asia',
    'Iran': 'Asia', 'Iraq': 'Asia', 'Israel': 'Asia', 'Japan': 'Asia', 'Jordan': 'Asia',
    'Kazakhstan': 'Asia', 'Kuwait': 'Asia', 'Kyrgyzstan': 'Asia', 'Laos': 'Asia',
    'Lebanon': 'Asia', 'Macau': 'Asia', 'Malaysia': 'Asia', 'Mongolia': 'Asia',
    'Myanmar': 'Asia', 'Nepal': 'Asia', 'Oman': 'Asia', 'Pakistan': 'Asia',
    'Palestine': 'Asia', 'Philippines': 'Asia', 'Qatar': 'Asia', 'Saudi Arabia': 'Asia',
    'Singapore': 'Asia', 'South Korea': 'Asia', 'Sri Lanka': 'Asia', 'Taiwan': 'Asia',
    'Tajikistan': 'Asia', 'Thailand': 'Asia', 'Turkey': 'Asia', 'United Arab Emirates': 'Asia',
    'Uzbekistan': 'Asia', 'Vietnam': 'Asia', 'Yemen': 'Asia', 'Armenia': 'Asia',
    'Azerbaijan': 'Asia', 'Georgia': 'Asia', 'Cyprus': 'Asia',

    # Europe
    'Albania': 'Europe', 'Austria': 'Europe', 'Belarus': 'Europe', 'Belgium': 'Europe',
    'Bosnia and Herzegovina': 'Europe', 'Bulgaria': 'Europe', 'Croatia': 'Europe',
    'Czech Republic': 'Europe', 'Denmark': 'Europe', 'Estonia': 'Europe', 'Finland': 'Europe',
    'France': 'Europe', 'Germany': 'Europe', 'Greece': 'Europe', 'Hungary': 'Europe',
    'Iceland': 'Europe', 'Ireland': 'Europe', 'Italy': 'Europe', 'Latvia': 'Europe',
    'Lithuania': 'Europe', 'Luxembourg': 'Europe', 'Malta': 'Europe', 'Moldova': 'Europe',
    'Montenegro': 'Europe', 'Netherlands': 'Europe', 'North Macedonia': 'Europe',
    'Norway': 'Europe', 'Poland': 'Europe', 'Portugal': 'Europe', 'Romania': 'Europe',
    'Russia': 'Europe', 'Serbia': 'Europe', 'Slovakia': 'Europe', 'Slovenia': 'Europe',
    'Spain': 'Europe', 'Sweden': 'Europe', 'Switzerland': 'Europe', 'Ukraine': 'Europe',
    'United Kingdom': 'Europe',

    # North America
    'Canada': 'North America', 'Costa Rica': 'North America', 'Cuba': 'North America',
    'Dominican Republic': 'North America', 'El Salvador': 'North America',
    'Guatemala': 'North America', 'Honduras': 'North America', 'Mexico': 'North America',
    'Nicaragua': 'North America', 'Puerto Rico': 'North America', 'United States': 'North America',

    # South America
    'Argentina': 'South America', 'Bolivia': 'South America', 'Brazil': 'South America',
    'Chile': 'South America', 'Colombia': 'South America', 'Ecuador': 'South America',
    'Paraguay': 'South America', 'Peru': 'South America', 'Uruguay': 'South America',
    'Venezuela': 'South America',

    # Africa
    'Algeria': 'Africa', 'Angola': 'Africa', 'Benin': 'Africa', 'Cameroon': 'Africa',
    'DR Congo': 'Africa', 'Egypt': 'Africa', 'Ethiopia': 'Africa', 'Gabon': 'Africa',
    'Ghana': 'Africa', 'Ivory Coast': 'Africa', 'Kenya': 'Africa', 'Madagascar': 'Africa',
    'Mauritius': 'Africa', 'Morocco': 'Africa', 'Mozambique': 'Africa', 'Nigeria': 'Africa',
    'Senegal': 'Africa', 'South Africa': 'Africa', 'Tanzania': 'Africa', 'Togo': 'Africa',
    'Tunisia': 'Africa', 'Uganda': 'Africa', 'Zimbabwe': 'Africa',

    # Oceania
    'Australia': 'Oceania', 'New Zealand': 'Oceania'
}

# 2. Load and prepare the data
df_iq = pd.read_csv('average-iq-by-country-2025.csv')
df_2024 = df_iq[['country', 'CountriesByIQ_AverageIQViaInternationalIQTest_avgIQ_2024']].copy()
df_2024.columns = ['country', 'iq_2024']
df_2024.dropna(subset=['iq_2024'], inplace=True)

# 3. Apply the mapping
df_2024['continent'] = df_2024['country'].map(continent_map)

# Check if any country was not mapped
unmapped_countries = df_2024[df_2024['continent'].isnull()]
if not unmapped_countries.empty:
    print("Warning: Unmapped countries found:")
    print(unmapped_countries['country'].tolist())

# 4. Group by continent and calculate statistics
continent_stats = df_2024.groupby('continent')['iq_2024'].agg(['mean', 'median', 'std', 'min', 'max', 'count']).sort_values(by='mean', ascending=False)
print("--- Thống kê IQ trung bình theo Châu lục (dữ liệu 2024) ---")
print(continent_stats)

# --- Visualizations ---
# 5. Bar chart of average IQ by continent
plt.figure(figsize=(10, 6))
sns.barplot(x=continent_stats.index, y='mean', data=continent_stats, palette='cividis')
plt.title('IQ trung bình theo từng Châu lục (2024)', fontsize=16)
plt.xlabel('Châu lục', fontsize=12)
plt.ylabel('IQ trung bình (2024)', fontsize=12)
plt.xticks(rotation=45, ha='right')
plt.tight_layout()
plt.savefig('average_iq_by_continent.png')
plt.clf()

# 6. Box plot of IQ distribution by continent
plt.figure(figsize=(12, 8))
order = continent_stats.index
sns.boxplot(x='continent', y='iq_2024', data=df_2024, order=order, palette='viridis')
sns.stripplot(x='continent', y='iq_2024', data=df_2024, order=order, color='black', alpha=0.3, jitter=True)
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