import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load the dataset
df = pd.read_csv('average-iq-by-country-2025.csv')

# --- EDA for the most recent year (2024) ---

# 1. Select and clean data for 2024
df_2024 = df[['country', 'CountriesByIQ_AverageIQViaInternationalIQTest_avgIQ_2024']].copy()
df_2024.columns = ['country', 'iq_2024']

# Drop rows where iq_2024 is missing, as we are focusing on this data
df_2024.dropna(subset=['iq_2024'], inplace=True)

# 2. Descriptive Statistics
print("--- Phân tích Dữ liệu Khám phá cho năm gần nhất (2024) ---")
print("\n### Thống kê mô tả cho IQ năm 2024:")
print(df_2024['iq_2024'].describe())

# --- Visualizations for 2024 data ---

# Set plot style
sns.set_style("whitegrid")

# 3. Distribution of IQ Scores (2024)
plt.figure(figsize=(10, 6))
sns.histplot(df_2024['iq_2024'], kde=True, bins=20)
plt.title('Phân phối chỉ số IQ trung bình năm 2024')
plt.xlabel('IQ trung bình (2024)')
plt.ylabel('Tần suất (Số lượng quốc gia)')
plt.savefig('iq_distribution_2024_focused.png')
plt.clf()

# 4. Top 15 Countries by IQ (2024)
top_15 = df_2024.sort_values(by='iq_2024', ascending=False).head(15)
plt.figure(figsize=(12, 8))
sns.barplot(x='iq_2024', y='country', data=top_15, palette='plasma')
plt.title('15 quốc gia có chỉ số IQ trung bình cao nhất (2024)')
plt.xlabel('IQ trung bình (2024)')
plt.ylabel('Quốc gia')
plt.savefig('top_15_iq_2024.png')
plt.clf()

# 5. Bottom 15 Countries by IQ (2024)
bottom_15 = df_2024.sort_values(by='iq_2024', ascending=True).head(15)
plt.figure(figsize=(12, 8))
sns.barplot(x='iq_2024', y='country', data=bottom_15, palette='viridis_r')
plt.title('15 quốc gia có chỉ số IQ trung bình thấp nhất (2024)')
plt.xlabel('IQ trung bình (2024)')
plt.ylabel('Quốc gia')
plt.savefig('bottom_15_iq_2024.png')
plt.clf()

print("\nĐã hoàn tất EDA cho năm 2024. Các biểu đồ đã được tạo:")
print("- iq_distribution_2024_focused.png")
print("- top_15_iq_2024.png")
print("- bottom_15_iq_2024.png")