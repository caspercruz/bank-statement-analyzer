def categorize(desc):
    desc = desc.lower()

    if "salary" in desc:
        return "Income"
    elif "atm" in desc:
        return "Cash"
    elif "amazon" in desc:
        return "Shopping"
    elif "bill" in desc:
        return "Utilities"
    else:
        return "Others"


def apply_category(df):
    df['category'] = df['description'].apply(categorize)
    return df