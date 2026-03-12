import seaborn as sns
import matplotlib.pyplot as plt
import numpy as np

def correlation_heatmap(df):
    df_plot = df.drop(columns=["Parch", "SibSp", "Survival_Label"], errors='ignore')
    corr = df_plot.corr(numeric_only=True)
    mask = np.triu(np.ones_like(corr, dtype=bool))
    sns.heatmap(corr, annot=True, cmap='coolwarm', mask=mask, linewidths=0.5)
    plt.title("Correlation Heatmap")
    plt.show()

def pairplot(df):
    sns.pairplot(df[["Age", "Fare", "Survived", "Pclass"]], hue="Survived", palette=["red","green"], diag_kind="kde")
    plt.suptitle("Relation between numeric variables", y=1.02)
    plt.show()