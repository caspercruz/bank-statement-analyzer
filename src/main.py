from extractor import load_excel
from cleaner import clean_data
from categorizer import apply_category
from analyzer import analyze
from report import plot_data

file_path = "../data/sample_statement.xlsx"

# STEP 1: Load
df = load_excel(file_path)

# STEP 2: Clean
df = clean_data(df)

# STEP 3: Categorize
df = apply_category(df)

# STEP 4: Analyze
summary, category_summary = analyze(df)

# STEP 5: Output results
print("\nFINANCIAL SUMMARY")
print(summary)

# STEP 6: Visualization
plot_data(category_summary)