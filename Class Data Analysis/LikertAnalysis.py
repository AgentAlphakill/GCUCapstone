import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
file_path = "C:/Users/jjjoo/Coding/CST-461/Class Data Analysis/Class Data Records -March S26 - Experiment and Research Queries - Data Records.csv"  # change this
df = pd.read_csv(file_path)

# Clean column names (remove extra spaces)
df.columns = df.columns.str.strip()

# Normalize casing in Category and Category Details columns
df["Category"] = df["Category"].str.strip().str.title()
df["Category Details"] = df["Category Details"].str.strip().str.title()

# Capitalize AI specifically
df["Category"] = df["Category"].str.replace("Ai", "AI", regex=False)
df["Category Details"] = df["Category Details"].str.replace("Chatgpt", "ChatGPT", regex=False).str.replace("Chatgpt+", "ChatGPT+", regex=False).str.replace("Claude Sonnet 4.5", "Claude Sonnet 4.5", regex=False)

# Map categories to themes
theme_mapping = {
    "AI": "Theme 1: AI-Based Sources",
    "Peer": "Theme 2: Human/Collaborative Sources",
    "Reflection": "Theme 2: Human/Collaborative Sources",
    "Company": "Theme 3: Official/Structured Sources",
    "Documentation": "Theme 3: Official/Structured Sources",
    "Provided Instructions": "Theme 3: Official/Structured Sources",
    "Forum": "Theme 4: Informal/External Sources",
    "Website": "Theme 4: Informal/External Sources",
    "Video": "Theme 4: Informal/External Sources",
    "Other": "Theme 4: Informal/External Sources"
}

df["Theme"] = df["Category"].map(theme_mapping)

# Ensure Likert column is numeric
df["Likert 1-5 Star Ranking"] = pd.to_numeric(df["Likert 1-5 Star Ranking"], errors='coerce')

# Drop rows with missing Likert values
df = df.dropna(subset=["Likert 1-5 Star Ranking"])

# -----------------------------
# FUNCTION: Compute statistics
# -----------------------------
def compute_stats(data, label):
    mode_val = data.mode()
    if len(mode_val) > 0:
        mode = mode_val.iloc[0]  # Take first mode if multiple
    else:
        mode = data.median()  # Fallback
    stats = {
        "Group": label,
        "Highest": data.max(),
        "Lowest": data.min(),
        "Mean": round(data.mean(), 2),
        "Median": data.median(),
        "Mode": mode,
        "Consistency": round(max(mode, data.mean(), data.median()) - min(mode, data.mean(), data.median()), 2)  # Range of the three measures
    }
    return stats

# -----------------------------
# GROUP ANALYSIS
# -----------------------------
results = []

for group_type in df["Category"].unique():
    group_data = df[df["Category"] == group_type]["Likert 1-5 Star Ranking"]
    results.append(compute_stats(group_data, group_type))

stats_df = pd.DataFrame(results)
print("\n=== Likert Summary Statistics by Category ===")
print(stats_df)

# -----------------------------
# THEME ANALYSIS
# -----------------------------
theme_results = []

for theme in df["Theme"].unique():
    theme_data = df[df["Theme"] == theme]["Likert 1-5 Star Ranking"]
    theme_results.append(compute_stats(theme_data, theme))

theme_stats_df = pd.DataFrame(theme_results)
print("\n=== Likert Summary Statistics by Theme ===")
print(theme_stats_df)

# -----------------------------
# THEME / CATEGORY ANALYSIS
# -----------------------------
category_stats = df.groupby(["Category", "Category Details"])["Likert 1-5 Star Ranking"].agg(
    ["mean", "median", lambda x: x.mode().iloc[0] if len(x.mode()) > 0 else x.median(), "max", "min"]
).reset_index()
category_stats.columns = ["Category", "Category Details", "Mean", "Median", "Mode", "Max", "Min"]
category_stats["Consistency"] = category_stats[["Mean", "Median", "Mode"]].apply(lambda row: round(max(row) - min(row), 2), axis=1)

print("\n=== Category Breakdown ===")
print(category_stats)

# -----------------------------
# VISUALIZATION
# -----------------------------
# Set style for better appearance
plt.style.use('seaborn-v0_8-darkgrid')

# Average Likert by Category - Main Comparison
group_means = df.groupby("Category")["Likert 1-5 Star Ranking"].mean().sort_values(ascending=False)

fig, ax = plt.subplots(figsize=(12, 6))
bars = ax.bar(range(len(group_means)), group_means.values, color='steelblue', edgecolor='navy', linewidth=1.5)

# Add value labels on bars
for i, (idx, val) in enumerate(zip(range(len(group_means)), group_means.values)):
    ax.text(idx, val + 0.1, f'{val:.2f}', ha='center', va='bottom', fontsize=11, fontweight='bold')

ax.set_xticks(range(len(group_means)))
ax.set_xticklabels(group_means.index, fontsize=11, fontweight='bold')
ax.set_ylabel("Average Likert Score (1-5)", fontsize=12, fontweight='bold')
ax.set_title("Average Likert Score by Category", fontsize=14, fontweight='bold', pad=20)
ax.set_ylim(0, 5.5)
ax.grid(axis='y', alpha=0.3)
fig.tight_layout()
fig.savefig("group_comparison.png", dpi=300, bbox_inches='tight')
plt.close()

# Average Likert by Theme - Main Comparison
theme_means = df.groupby("Theme")["Likert 1-5 Star Ranking"].mean().sort_values(ascending=False)

fig, ax = plt.subplots(figsize=(12, 6))
bars = ax.bar(range(len(theme_means)), theme_means.values, color='steelblue', edgecolor='navy', linewidth=1.5)

# Add value labels on bars
for i, (idx, val) in enumerate(zip(range(len(theme_means)), theme_means.values)):
    ax.text(idx, val + 0.1, f'{val:.2f}', ha='center', va='bottom', fontsize=11, fontweight='bold')

ax.set_xticks(range(len(theme_means)))
ax.set_xticklabels(theme_means.index, fontsize=11, fontweight='bold')
ax.set_ylabel("Average Likert Score (1-5)", fontsize=12, fontweight='bold')
ax.set_title("Average Likert Score by Theme", fontsize=14, fontweight='bold', pad=20)
ax.set_ylim(0, 5.5)
ax.grid(axis='y', alpha=0.3)
fig.tight_layout()
fig.savefig("theme_comparison.png", dpi=300, bbox_inches='tight')
plt.close()

# Category Details comparison per Category
for category in sorted(df["Category"].unique()):
    subset = df[df["Category"] == category]
    detail_means = subset.groupby("Category Details")["Likert 1-5 Star Ranking"].mean().sort_values(ascending=False)
    
    fig, ax = plt.subplots(figsize=(14, 7))
    bars = ax.bar(range(len(detail_means)), detail_means.values, color='teal', edgecolor='darkslategray', linewidth=1.5)
    
    # Add value labels on bars
    for i, (idx, val) in enumerate(zip(range(len(detail_means)), detail_means.values)):
        ax.text(idx, val + 0.1, f'{val:.2f}', ha='center', va='bottom', fontsize=9, fontweight='bold')
    
    ax.set_xticks(range(len(detail_means)))
    ax.set_xticklabels(detail_means.index, fontsize=10, fontweight='bold', rotation=45, ha='right')
    ax.set_ylabel("Average Likert Score (1-5)", fontsize=12, fontweight='bold')
    ax.set_title(f"{category} - Details Comparison", fontsize=14, fontweight='bold', pad=20)
    ax.set_ylim(0, 5.5)
    ax.grid(axis='y', alpha=0.3)
    fig.tight_layout()
    fig.savefig(f"{category}_details_comparison.png", dpi=300, bbox_inches='tight')
    plt.close()

# Consistency Analysis: Range between Mode, Median, Mean
consistency_data = stats_df.set_index("Group")[["Mean", "Median", "Mode", "Consistency"]].sort_values("Consistency")

fig, ax = plt.subplots(figsize=(12, 6))
bars = ax.bar(range(len(consistency_data)), consistency_data["Consistency"], color='coral', edgecolor='darkred', linewidth=1.5)

# Add value labels
for i, val in enumerate(consistency_data["Consistency"]):
    ax.text(i, val + 0.05, f'{val:.2f}', ha='center', va='bottom', fontsize=11, fontweight='bold')

ax.set_xticks(range(len(consistency_data)))
ax.set_xticklabels(consistency_data.index, fontsize=11, fontweight='bold', rotation=45, ha='right')
ax.set_ylabel("Consistency Range (Max - Min of Mode, Median, Mean)", fontsize=12, fontweight='bold')
ax.set_title("Consistency of Likert Ratings by Category\n(Lower = More Consistent)", fontsize=14, fontweight='bold', pad=20)
ax.set_ylim(0, consistency_data["Consistency"].max() + 0.5)
ax.grid(axis='y', alpha=0.3)
fig.tight_layout()
fig.savefig("consistency_comparison.png", dpi=300, bbox_inches='tight')
plt.close()

# Consistency Analysis for Themes: Range between Mode, Median, Mean
theme_consistency_data = theme_stats_df.set_index("Group")[["Mean", "Median", "Mode", "Consistency"]].sort_values("Consistency")

fig, ax = plt.subplots(figsize=(12, 6))
bars = ax.bar(range(len(theme_consistency_data)), theme_consistency_data["Consistency"], color='coral', edgecolor='darkred', linewidth=1.5)

# Add value labels
for i, val in enumerate(theme_consistency_data["Consistency"]):
    ax.text(i, val + 0.05, f'{val:.2f}', ha='center', va='bottom', fontsize=11, fontweight='bold')

ax.set_xticks(range(len(theme_consistency_data)))
ax.set_xticklabels(theme_consistency_data.index, fontsize=11, fontweight='bold', rotation=45, ha='right')
ax.set_ylabel("Consistency Range (Max - Min of Mode, Median, Mean)", fontsize=12, fontweight='bold')
ax.set_title("Consistency of Likert Ratings by Theme\n(Lower = More Consistent)", fontsize=14, fontweight='bold', pad=20)
ax.set_ylim(0, theme_consistency_data["Consistency"].max() + 0.5)
ax.grid(axis='y', alpha=0.3)
fig.tight_layout()
fig.savefig("theme_consistency_comparison.png", dpi=300, bbox_inches='tight')
plt.close()

# Detailed view: Mode, Median, Mean for each category
fig, ax = plt.subplots(figsize=(14, 8))
categories = consistency_data.index
x = range(len(categories))
ax.plot(x, consistency_data["Mean"], marker='o', label='Mean', color='blue', linewidth=2)
ax.plot(x, consistency_data["Median"], marker='s', label='Median', color='green', linewidth=2)
ax.plot(x, consistency_data["Mode"], marker='^', label='Mode', color='red', linewidth=2)

ax.set_xticks(x)
ax.set_xticklabels(categories, fontsize=10, fontweight='bold', rotation=45, ha='right')
ax.set_ylabel("Likert Score (1-5)", fontsize=12, fontweight='bold')
ax.set_title("Mode, Median, and Mean Comparison by Category", fontsize=14, fontweight='bold', pad=20)
ax.set_ylim(1, 5)
ax.legend()
ax.grid(axis='y', alpha=0.3)
fig.tight_layout()
fig.savefig("measures_comparison.png", dpi=300, bbox_inches='tight')
plt.close()

# Category Count Graph
category_counts = df["Category"].value_counts().sort_values(ascending=False)

fig, ax = plt.subplots(figsize=(12, 6))
bars = ax.bar(range(len(category_counts)), category_counts.values, color='skyblue', edgecolor='blue', linewidth=1.5)

for i, (idx, val) in enumerate(zip(range(len(category_counts)), category_counts.values)):
    ax.text(idx, val + 0.5, f'{val}', ha='center', va='bottom', fontsize=11, fontweight='bold')

ax.set_xticks(range(len(category_counts)))
ax.set_xticklabels(category_counts.index, fontsize=11, fontweight='bold', rotation=45, ha='right')
ax.set_ylabel("Number of Responses", fontsize=12, fontweight='bold')
ax.set_title("Number of Responses per Category", fontsize=14, fontweight='bold', pad=20)
ax.grid(axis='y', alpha=0.3)
fig.tight_layout()
fig.savefig("category_counts.png", dpi=300, bbox_inches='tight')
plt.close()

# Theme Count Graph
theme_counts = df["Theme"].value_counts().sort_values(ascending=False)

fig, ax = plt.subplots(figsize=(12, 6))
bars = ax.bar(range(len(theme_counts)), theme_counts.values, color='skyblue', edgecolor='blue', linewidth=1.5)

for i, (idx, val) in enumerate(zip(range(len(theme_counts)), theme_counts.values)):
    ax.text(idx, val + 0.5, f'{val}', ha='center', va='bottom', fontsize=11, fontweight='bold')

ax.set_xticks(range(len(theme_counts)))
ax.set_xticklabels(theme_counts.index, fontsize=11, fontweight='bold', rotation=45, ha='right')
ax.set_ylabel("Number of Responses", fontsize=12, fontweight='bold')
ax.set_title("Number of Responses per Theme", fontsize=14, fontweight='bold', pad=20)
ax.grid(axis='y', alpha=0.3)
fig.tight_layout()
fig.savefig("theme_counts.png", dpi=300, bbox_inches='tight')
plt.close()

# Separate graphs for Mean, Median, Mode
measures = ["Mean", "Median", "Mode"]
colors = ['blue', 'green', 'red']

for measure, color in zip(measures, colors):
    data = stats_df.set_index("Group")[measure].sort_values(ascending=False)
    fig, ax = plt.subplots(figsize=(12, 6))
    bars = ax.bar(range(len(data)), data.values, color=color, edgecolor='black', linewidth=1.5)
    
    for i, val in enumerate(data.values):
        ax.text(i, val + 0.05, f'{val:.2f}', ha='center', va='bottom', fontsize=11, fontweight='bold')
    
    ax.set_xticks(range(len(data)))
    ax.set_xticklabels(data.index, fontsize=11, fontweight='bold', rotation=45, ha='right')
    ax.set_ylabel(f"{measure} Likert Score (1-5)", fontsize=12, fontweight='bold')
    ax.set_title(f"{measure} Likert Score by Category", fontsize=14, fontweight='bold', pad=20)
    ax.set_ylim(0, 5.5)
    ax.grid(axis='y', alpha=0.3)
    fig.tight_layout()
    fig.savefig(f"{measure.lower()}_comparison.png", dpi=300, bbox_inches='tight')
    plt.close()

# Separate graphs for Mean, Median, Mode for Themes
for measure, color in zip(measures, colors):
    data = theme_stats_df.set_index("Group")[measure].sort_values(ascending=False)
    fig, ax = plt.subplots(figsize=(12, 6))
    bars = ax.bar(range(len(data)), data.values, color=color, edgecolor='black', linewidth=1.5)
    
    for i, val in enumerate(data.values):
        ax.text(i, val + 0.05, f'{val:.2f}', ha='center', va='bottom', fontsize=11, fontweight='bold')
    
    ax.set_xticks(range(len(data)))
    ax.set_xticklabels(data.index, fontsize=11, fontweight='bold', rotation=45, ha='right')
    ax.set_ylabel(f"{measure} Likert Score (1-5)", fontsize=12, fontweight='bold')
    ax.set_title(f"{measure} Likert Score by Theme", fontsize=14, fontweight='bold', pad=20)
    ax.set_ylim(0, 5.5)
    ax.grid(axis='y', alpha=0.3)
    fig.tight_layout()
    fig.savefig(f"theme_{measure.lower()}_comparison.png", dpi=300, bbox_inches='tight')
    plt.close()

# Outlier Analysis
def detect_outliers_iqr(data):
    Q1 = data.quantile(0.25)
    Q3 = data.quantile(0.75)
    IQR = Q3 - Q1
    lower_bound = Q1 - 1.5 * IQR
    upper_bound = Q3 + 1.5 * IQR
    outliers = data[(data < lower_bound) | (data > upper_bound)]
    return len(outliers), outliers.tolist()

outlier_results = []
for category in df["Category"].unique():
    data = df[df["Category"] == category]["Likert 1-5 Star Ranking"]
    count, values = detect_outliers_iqr(data)
    outlier_results.append({"Category": category, "Outlier Count": count, "Outlier Values": values})

outliers_df = pd.DataFrame(outlier_results)
outliers_df = outliers_df.sort_values("Outlier Count", ascending=False)

fig, ax = plt.subplots(figsize=(12, 6))
bars = ax.bar(range(len(outliers_df)), outliers_df["Outlier Count"], color='orange', edgecolor='darkorange', linewidth=1.5)

for i, val in enumerate(outliers_df["Outlier Count"]):
    ax.text(i, val + 0.1, f'{val}', ha='center', va='bottom', fontsize=11, fontweight='bold')

ax.set_xticks(range(len(outliers_df)))
ax.set_xticklabels(outliers_df["Category"], fontsize=11, fontweight='bold', rotation=45, ha='right')
ax.set_ylabel("Number of Outliers", fontsize=12, fontweight='bold')
ax.set_title("Number of Outliers per Category (IQR Method)", fontsize=14, fontweight='bold', pad=20)
ax.grid(axis='y', alpha=0.3)
fig.tight_layout()
fig.savefig("outliers_comparison.png", dpi=300, bbox_inches='tight')
plt.close()

# Outlier Analysis for Themes
theme_outlier_results = []
for theme in df["Theme"].unique():
    data = df[df["Theme"] == theme]["Likert 1-5 Star Ranking"]
    count, values = detect_outliers_iqr(data)
    theme_outlier_results.append({"Theme": theme, "Outlier Count": count, "Outlier Values": values})

theme_outliers_df = pd.DataFrame(theme_outlier_results)
theme_outliers_df = theme_outliers_df.sort_values("Outlier Count", ascending=False)

fig, ax = plt.subplots(figsize=(12, 6))
bars = ax.bar(range(len(theme_outliers_df)), theme_outliers_df["Outlier Count"], color='orange', edgecolor='darkorange', linewidth=1.5)

for i, val in enumerate(theme_outliers_df["Outlier Count"]):
    ax.text(i, val + 0.1, f'{val}', ha='center', va='bottom', fontsize=11, fontweight='bold')

ax.set_xticks(range(len(theme_outliers_df)))
ax.set_xticklabels(theme_outliers_df["Theme"], fontsize=11, fontweight='bold', rotation=45, ha='right')
ax.set_ylabel("Number of Outliers", fontsize=12, fontweight='bold')
ax.set_title("Number of Outliers per Theme (IQR Method)", fontsize=14, fontweight='bold', pad=20)
ax.grid(axis='y', alpha=0.3)
fig.tight_layout()
fig.savefig("theme_outliers_comparison.png", dpi=300, bbox_inches='tight')
plt.close()

# Comparison: Box Plot for distributions
fig, ax = plt.subplots(figsize=(14, 8))
categories = sorted(df["Category"].unique())
data_to_plot = [df[df["Category"] == cat]["Likert 1-5 Star Ranking"].values for cat in categories]
ax.boxplot(data_to_plot, labels=categories, patch_artist=True, boxprops=dict(facecolor='lightblue'), medianprops=dict(color='red'))
ax.set_ylabel("Likert Score (1-5)", fontsize=12, fontweight='bold')
ax.set_title("Distribution Comparison: Box Plot of Likert Scores by Category", fontsize=14, fontweight='bold', pad=20)
ax.grid(axis='y', alpha=0.3)
fig.tight_layout()
fig.savefig("distribution_comparison.png", dpi=300, bbox_inches='tight')
plt.close()

# Comparison: Box Plot for Theme distributions
fig, ax = plt.subplots(figsize=(14, 8))
themes = sorted(df["Theme"].unique())
theme_data_to_plot = [df[df["Theme"] == theme]["Likert 1-5 Star Ranking"].values for theme in themes]
ax.boxplot(theme_data_to_plot, labels=themes, patch_artist=True, boxprops=dict(facecolor='lightblue'), medianprops=dict(color='red'))
ax.set_ylabel("Likert Score (1-5)", fontsize=12, fontweight='bold')
ax.set_title("Distribution Comparison: Box Plot of Likert Scores by Theme", fontsize=14, fontweight='bold', pad=20)
ax.grid(axis='y', alpha=0.3)
fig.tight_layout()
fig.savefig("theme_distribution_comparison.png", dpi=300, bbox_inches='tight')
plt.close()

# -----------------------------
print("\n=== Theme Comparison ===")

theme_means = df.groupby("Theme")["Likert 1-5 Star Ranking"].mean().sort_values(ascending=False)

for theme, mean_val in theme_means.items():
    print(f"{theme} Mean: {round(mean_val, 2)}")

# Compare differences
print("\nTheme Differences (from highest to lowest):")
themes_list = theme_means.index.tolist()
for i in range(len(themes_list)):
    for j in range(i+1, len(themes_list)):
        theme1, theme2 = themes_list[i], themes_list[j]
        diff = theme_means[theme1] - theme_means[theme2]
        print(f"{theme1} vs {theme2}: {round(diff, 2)}")

print("\n=== Outlier Analysis ===")
print(outliers_df)

print("\n=== Theme Outlier Analysis ===")
print(theme_outliers_df)

# -----------------------------
# OPTIONAL: EXPORT RESULTS
# -----------------------------
stats_df.to_csv("likert_summary_stats.csv", index=False)
category_stats.to_csv("likert_category_stats.csv", index=False)
outliers_df.to_csv("outliers_analysis.csv", index=False)
theme_stats_df.to_csv("likert_theme_stats.csv", index=False)
theme_outliers_df.to_csv("theme_outliers_analysis.csv", index=False)

print("\nAnalysis complete. Graphs and CSV files saved.")