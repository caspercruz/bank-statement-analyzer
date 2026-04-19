import pandas as pd
def clean_data(df):
    df.columns = df.columns.str.lower().str.strip()
    df = df.dropna()

    df['date'] = pd.to_datetime(df['date'])
    df['amount'] = df['amount'].astype(float)

    return df