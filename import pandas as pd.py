import pandas as pd

# Load datasets
df_depression = pd.read_csv('C:/Users/yoshi/Desktop/minor project/adult-depression-lghc-indicator-24.csv')
df_suicide_rates = pd.read_csv('C:/Users/yoshi/Desktop/minor project/Age-standardized suicide rates.csv')
df_suicide_demographics = pd.read_csv('C:/Users/yoshi/Desktop/minor project/Death_rates_for_suicide__by_sex__race__Hispanic_origin__and_age__United_States.csv')
df_child_health = pd.read_csv('C:/Users/yoshi/Desktop/minor project/Health_conditions_among_children_under_age_18__by_selected_characteristics__United_States.csv')

# -------------------- CLEANING --------------------

# Helper function to standardize columns
def clean_columns(df):
    df.columns = df.columns.str.strip().str.lower().str.replace(' ', '_').str.replace(r'[^\w\s]', '', regex=True)
    return df

# Apply to all datasets
df_depression = clean_columns(df_depression)
df_suicide_rates = clean_columns(df_suicide_rates)
df_suicide_demographics = clean_columns(df_suicide_demographics)
df_child_health = clean_columns(df_child_health)

# Drop null-heavy or irrelevant columns (customize based on actual data)
df_depression = df_depression.dropna(subset=['age', 'sex', 'depression_percent'], how='any')
df_suicide_rates = df_suicide_rates.dropna(subset=['age', 'sex', 'suicide_rate'], how='any')
df_suicide_demographics = df_suicide_demographics.dropna(subset=['age', 'race', 'death_rate'], how='any')
df_child_health = df_child_health.dropna(subset=['age', 'condition', 'percent'], how='any')

# Normalize age column (make sure they're in the same format)
for df in [df_depression, df_suicide_rates, df_suicide_demographics, df_child_health]:
    df['age'] = df['age'].astype(str).str.replace(' years', '').str.strip()

# One-hot encode categorical variables (sex, race, condition)
df_depression = pd.get_dummies(df_depression, columns=['sex'], drop_first=True)
df_suicide_demographics = pd.get_dummies(df_suicide_demographics, columns=['sex', 'race'], drop_first=True)
df_child_health = pd.get_dummies(df_child_health, columns=['condition'], drop_first=True)

# -------------------- MERGING --------------------

# Merge based on age and year where possible
merged = df_depression.merge(df_suicide_rates, on=['age', 'year'], how='inner', suffixes=('_depr', '_suic'))
merged = merged.merge(df_suicide_demographics, on=['age', 'year'], how='inner')
merged = merged.merge(df_child_health, on=['age', 'year'], how='left')  # left join for children data

# -------------------- FINAL CLEANUP --------------------

# Drop duplicates and reset index
merged.drop_duplicates(inplace=True)
merged.reset_index(drop=True, inplace=True)

# Print shape and columns
print("Final merged dataset shape:", merged.shape)
print("Columns:", merged.columns.tolist())

# Save cleaned dataset
merged.to_csv("cleaned_mental_health_data.csv", index=False)
