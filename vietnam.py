import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load the dataset
df = pd.read_csv('average-iq-by-country-2025.csv')

# --- Analysis for Vietnam vs. The World (2024 data) ---

# 1. Select and clean data for 2024
df_2024 = df[['country', 'CountriesByIQ_AverageIQViaInternationalIQTest_avgIQ_2024']].copy()
df_2024.columns = ['country', 'iq_2024']
df_2024.dropna(subset=['iq_2024'], inplace=True)

# 2. Find Vietnam's data
vietnam_iq = df_2024[df_2024['country'] == 'Vietnam']
vietnam_score = None
if not vietnam_iq.empty:
    vietnam_score = vietnam_iq['iq_2024'].iloc[0]

# 3. Calculate Global Statistics
global_average_iq = df_2024['iq_2024'].mean()
global_median_iq = df_2024['iq_2024'].median()
total_countries = len(df_2024)

# 4. Determine Vietnam's Rank
df_2024_sorted = df_2024.sort_values(by='iq_2024', ascending=False).reset_index(drop=True)
vietnam_rank = -1
if vietnam_score is not None:
    # Get the index (which is rank - 1) and add 1 for the rank
    vietnam_rank = df_2024_sorted[df_2024_sorted['country'] == 'Vietnam'].index[0] + 1

# --- Print out the results ---
print("--- So sánh Việt Nam với Thế giới (dữ liệu IQ 2024) ---")
if vietnam_score is not None:
    print(f"\nChỉ số IQ trung bình của Việt Nam năm 2024 là: {vietnam_score:.2f}")
    print(f"Xếp hạng của Việt Nam: {vietnam_rank} trên tổng số {total_countries} quốc gia/vùng lãnh thổ có dữ liệu.")
else:
    print("\nKhông tìm thấy dữ liệu IQ năm 2024 cho Việt Nam trong tệp.")

print(f"\nIQ trung bình toàn cầu: {global_average_iq:.2f}")
print(f"IQ trung vị (median) toàn cầu: {global_median_iq:.2f}")

if vietnam_score is not None:
    if vietnam_score > global_average_iq:
        print("=> IQ của Việt Nam cao hơn mức trung bình toàn cầu.")
    else:
        print("=> IQ của Việt Nam thấp hơn mức trung bình toàn cầu.")
else:
    # Even if Vietnam's data is missing, we can still create a plot
    # of the global distribution for context.
    vietnam_score = 0 # Placeholder for plotting if missing

# 5. Visualize the comparison
plt.figure(figsize=(15, 10))

# Create a color list: highlight Vietnam
colors = ['lightgrey'] * total_countries
if vietnam_rank != -1:
    colors[vietnam_rank - 1] = 'red'

# Plot
ax = sns.barplot(x='iq_2024', y='country', data=df_2024_sorted, palette=colors)
plt.title(f'So sánh chỉ số IQ của Việt Nam với các quốc gia khác (2024)', fontsize=16)
plt.xlabel('IQ trung bình (2024)', fontsize=12)
plt.ylabel('Quốc gia', fontsize=12)

# Set y-axis labels to be smaller
plt.yticks(fontsize=8)

# Add a line for the global average
plt.axvline(x=global_average_iq, color='blue', linestyle='--', linewidth=2, label=f'Trung bình toàn cầu ({global_average_iq:.2f})')
plt.legend()

# Annotate Vietnam's bar
if vietnam_rank != -1:
    ax.get_yticklabels()[vietnam_rank - 1].set_color('red')
    ax.get_yticklabels()[vietnam_rank - 1].set_weight('bold')


plt.tight_layout()
plt.savefig('vietnam_vs_world_iq.png')
print("\nĐã tạo biểu đồ so sánh 'vietnam_vs_world_iq.png'.")