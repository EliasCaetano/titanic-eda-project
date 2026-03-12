import pandas as pd

def clean_data(df):
    
    df = df.drop(columns=["PassengerId", "Name", "Ticket", "Cabin"])

    df["Age"] = df["Age"].fillna(df["Age"].median())

    df = df.dropna(subset=["Embarked"])

    return df
    