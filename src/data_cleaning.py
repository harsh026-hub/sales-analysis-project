import pandas as pd

def clean_data(file_path):
    df = pd.read_csv(file_path, encoding='latin1')

    # Convert dates
    df['Order Date'] = pd.to_datetime(df['Order Date'])
    df['Ship Date'] = pd.to_datetime(df['Ship Date'])

    # Remove duplicates
    df = df.drop_duplicates()

    # Handle missing values
    df = df.ffill()

    # Create new columns
    df['Year'] = df['Order Date'].dt.year
    df['Month'] = df['Order Date'].dt.month

    return df


if __name__ == "__main__":
    df = clean_data("data/superstore.csv")
    df.to_csv("output/cleaned_data.csv", index=False)
    print("Data cleaned and saved.")