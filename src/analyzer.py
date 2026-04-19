def analyze(df):
    income = df[df['amount'] > 0]['amount'].sum()
    expense = df[df['amount'] < 0]['amount'].sum()

    balance = income + expense

    category_summary = df.groupby("category")['amount'].sum()

    return {
        "Total Income": income,
        "Total Expense": abs(expense),
        "Balance": balance
    }, category_summary