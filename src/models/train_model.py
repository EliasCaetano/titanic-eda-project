import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression

def train_model(df):

    #Feature selection
    features = ['Pclass', 'Sex', 'Age', 'SibSp', 'Parch', 'Fare']
    target = 'Survived'

    data = df[features + [target]].copy()

    #Convert sex to numeric
    data['Sex'] = data['Sex'].map({'male': 0, 'female': 1})

    #Drop missing values
    data = data.dropna()

    x = data[features]
    y = data[target]

    #Train test split
    X_train, X_test, y_train, y_test = train_test_split(
        x,
        y,
        test_size=0.2,
        random_state=42
    )

    #Create model
    model = LogisticRegression()

    #Train model
    model.fit(X_train, y_train)

    return model, X_test, y_test
