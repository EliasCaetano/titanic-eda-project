from src.data.load_data import load_data
from src.data.clean_data import clean_data

def build_data():

    # Load the raw dataset
    df = load_data('data/raw/titanic-dataset.csv')

    # Clean the dataset
    cleaned_df = clean_data(df)

    # Build cleaned dataset
    cleaned_df.to_csv('data/processed/titanic-dataset-cleaned.csv', index=False)

    print("Data building completed. Cleaned dataset saved to 'data/processed/titanic-dataset-cleaned.csv'.")

if __name__ == "__main__":
    build_data()