import seaborn as sns
import matplotlib.pyplot as plt
from src.visualizations.helper_functions import add_bar_values, update_surv_values


def survival_count(df):
    df_plot = update_surv_values(df)
    vis = sns.countplot(x="Survival_Label", hue="Survival_Label", data=df_plot, palette=['red','green'])
    add_bar_values(vis)
    plt.title("Survival Count")
    plt.xlabel("Survived")
    plt.ylabel("Count")
    plt.show()

def survival_by_gender(df):
    df_plot = update_surv_values(df)
    vis = sns.countplot(x="Survival_Label", hue="Sex", data=df_plot, palette=['lightblue', 'pink'])
    add_bar_values(vis)    
    plt.title("Survival Count by Gender")
    plt.xlabel("Survived")
    plt.ylabel("Count")
    plt.show()

def survival_by_class(df):
    df_plot = update_surv_values(df)
    vis = sns.countplot(x="Survival_Label", hue="Pclass", data=df_plot, palette='Set2')
    add_bar_values(vis)
    plt.title("Survival Count by Passenger Class")
    plt.xlabel("Survived")
    plt.ylabel("Count")
    plt.show()


