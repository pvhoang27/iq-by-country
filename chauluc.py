import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import pycountry_convert as pc

# --- Function to get continent from country name ---
def country_to_continent(country_name):
    """
    Converts a country name to its continent name.
    Handles special cases and exceptions.
    """
    # Special cases for names not recognized by the library
    special_cases = {
        'Hong Kong': 'Asia',
        'Macau': 'Asia',
        'Taiwan': 'Asia',
        'South Korea': 'Asia',
        'Russia': 'Europe', # Geographically complex, often considered part of Europe in these contexts
        'Vietnam': 'Asia',
        'Palestine': 'Asia',
        'Eswatini': 'Africa',
        'Czechia': 'Europe' # 'Czech Republic' is the standard name
    }
    if country_name in special_cases:
        return special_cases[country_name]
    
    try:
        country_alpha2 = pc.country_name_to_country_alpha2(country_name)
        country_continent_code = pc.country_alpha2_to_continent_code(country_alpha2)
        country_continent_name = pc.convert_continent_code_to_continent_name(country_continent_code)
        return country_continent_name
    except (KeyError, AttributeError):
        # Return 'Other' for names that can't be converted
        return 'Other'

# --- Main Analysis ---

# 1. Load and prepare the data
df = pd.read_csv('average-iq-by-country-2025.csv')
df_2024 = df[['country', 'CountriesByIQ_AverageIQViaInternationalIQTest_avgIQ_2024']].copy()
df_2024.columns = ['country', 'iq_2024']
df_2024.dropna(subset=['iq_2024'], inplace=True)

# 2. Add continent information
df_2024['continent'] = df_2024['country'].apply(country_to_continent)

# Filter out the 'Other' category for a cleaner analysis if it has few members
if 'Other' in df_2024['continent'].value_counts() and df_2024['continent'].value_counts()['Other'] < 3:
    df_2024 = df_2024[df_2024['continent'] != 'Other']

# 3. Calculate statistics by continent
continent_stats = df_2024.groupby('continent')['iq_2024'].agg(['mean', 'median', 'std', 'min', 'max', 'count']).sort_values(by='mean', ascending=False)

print("--- Thống kê IQ trung bình theo Châu lục (dữ liệu 2024) ---")
print(continent_stats)

# --- Visualizations ---

# 4. Bar chart of average IQ by continent
plt.figure(figsize=(10, 6))
sns.barplot(x=continent_stats.index, y='mean', data=continent_stats, palette='cividis')
plt.title('IQ trung bình theo từng Châu lục (2024)', fontsize=16)
plt.xlabel('Châu lục', fontsize=12)
plt.ylabel('IQ trung bình (2024)', fontsize=12)
plt.xticks(rotation=45)
plt.savefig('average_iq_by_continent.png')
plt.clf()

# 5. Box plot of IQ distribution by continent
plt.figure(figsize=(12, 8))
order = continent_stats.index # Use the same order as the bar chart
sns.boxplot(x='continent', y='iq_2024', data=df_2024, order=order, palette='viridis')
sns.stripplot(x='continent', y='iq_2024', data=df_2024, order=order, color='black', alpha=0.3, jitter=True)
plt.title('Phân phối chỉ số IQ theo từng Châu lục (2024)', fontsize=16)
plt.xlabel('Châu lục', fontsize=12)
plt.ylabel('IQ (2024)', fontsize=12)
plt.xticks(rotation=45)
plt.savefig('iq_distribution_by_continent_boxplot.png')
plt.clf()

print("\nĐã tạo các biểu đồ so sánh châu lục:")
print("- average_iq_by_continent.png")
print("- iq_distribution_by_continent_boxplot.png")