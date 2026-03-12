from src.data.load_data import load_data
from src.models.train_model import train_model
from src.models.evaluate_model import evaluate_model

# Survival plots
from src.visualizations.survival_plots import (
    survival_count,
    survival_by_gender,
    survival_by_class,
)

# Distribution plots
from src.visualizations.distribution_plots import (
    age_distribution,
    age_distribution_by_gender,
    age_distribution_by_survival,
    fare_distribution,
    age_distribution_by_survival_boxplot,
    fare_distribution_by_survival_boxplot,
)

# Correlation plots
from src.visualizations.correlation_plots import (
    correlation_heatmap,
    pairplot,
)

# Machine Learning
from src.models.train_model import train_model
from src.models.evaluate_model import evaluate_model


def main():

    # Load dataset
    df = load_data("data/processed/titanic-dataset-cleaned.csv")

    print("Dataset loaded successfully")

    # ------------------------
    # Survival Visualizations
    # ------------------------

    survival_count(df)
    survival_by_gender(df)
    survival_by_class(df)

    # ------------------------
    # Distribution Visualizations
    # ------------------------

    age_distribution(df)
    age_distribution_by_gender(df)
    age_distribution_by_survival(df)
    fare_distribution(df)
    age_distribution_by_survival_boxplot(df)
    fare_distribution_by_survival_boxplot(df)

    # ------------------------
    # Correlation Visualizations
    # ------------------------

    correlation_heatmap(df)
    pairplot(df)

    # ------------------------
    # Machine Learning Model
    # ------------------------

    print("\nTraining Machine Learning Model...")

    model, X_test, y_test = train_model(df)

    print("Model trained successfully")

    evaluate_model(model, X_test, y_test)


if __name__ == "__main__":
    main()