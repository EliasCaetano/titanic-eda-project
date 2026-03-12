import seaborn as sns
import matplotlib.pyplot as plt
from src.visualizations.helper_functions import update_surv_values

def age_distribution(df):
    sns.histplot(data=df, x='Age', multiple='stack')
    plt.title("Age Distribution")
    plt.xlabel("Age")
    plt.ylabel("Count")
    plt.show()

def age_distribution_by_gender(df):
    sns.histplot(data=df, x='Age', hue='Sex', multiple='stack', palette=['lightblue', 'pink'])
    plt.title("Age Distribution by Gender")
    plt.xlabel("Age")
    plt.ylabel("Count")
    plt.show()

def age_distribution_by_survival(df):
    df_plot = update_surv_values(df)
    sns.histplot(data=df_plot, x='Age', hue='Survival_Label', multiple='stack', palette=['red', 'green'])
    plt.title("Age Distribution by Survival")
    plt.xlabel("Age")
    plt.ylabel("Count")
    plt.show()

def fare_distribution(df):
    sns.histplot(df["Fare"], bins=30, kde=True, color="orange", log_scale=True)
    plt.title("Fare Distribution")
    plt.xlabel("Fare")
    plt.ylabel("Quantity")
    plt.show()

def age_distribution_by_survival_boxplot(df):
    sns.boxplot(x="Survived", y="Age", data=df, hue="Survived", palette=['red', 'green'])
    sns.stripplot(x="Survived", y="Age", data=df, color="black", alpha=0.3)
    plt.title("Age Distribution by Survival")
    plt.xlabel("Survived")
    plt.ylabel("Age")
    plt.show()

def fare_distribution_by_survival_boxplot(df):
    sns.boxplot(x="Survived", y="Fare", data=df, hue='Survived', palette=['red', 'green'])
    sns.stripplot(x="Survived", y="Fare", data=df, color="black", alpha=0.3)
    plt.title("Fare Distribution by Survival")
    plt.xlabel("Survived")
    plt.ylabel("Fare")
    plt.show()

