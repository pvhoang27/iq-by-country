import pandas as pd

# Load the dataset and get the list of unique countries with 2024 IQ data
df_iq = pd.read_csv('average-iq-by-country-2025.csv')
df_iq_2024 = df_iq[['country', 'CountriesByIQ_AverageIQViaInternationalIQTest_avgIQ_2024']].copy()
df_iq_2024.columns = ['country', 'iq_2024']
df_iq_2024.dropna(subset=['iq_2024'], inplace=True)

# Get the unique country names to build the manual map
unique_countries = df_iq_2024['country'].unique()
print("Unique countries to be mapped:")
print(sorted(unique_countries))