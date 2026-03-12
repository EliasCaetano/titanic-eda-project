# Titanic Survival Analysis – EDA & Machine Learning

This project performs an exploratory data analysis (EDA) and builds a simple machine learning model to predict passenger survival on the Titanic.

The goal of the project is to demonstrate a complete beginner-level data science workflow including data cleaning, visualization, and predictive modeling.

## PROJECT OBJECTIVES

- Perform exploratory data analysis on the Titanic dataset
- Visualize survival patterns among passengers
- Identify important variables related to survival
- Train a machine learning model to predict survival
- Evaluate model performance using standard metrics

## PROJECT STRUCTURE

```
titanic-eda-project
│
├── data
│ ├── raw
│ └── processed
│
├── notebooks
│ └── eda-titanic-cleaned.ipynb
│
├── reports
│ └── insights.md
│
├── src
│ ├── data
│ │ ├── load_data.py
│ │ ├── clean_data.py
│ │ └── build_dataset.py
│ ├── visualizations
│ │ ├── survival_plots.py
│ │ ├── distribution_plots.py
│ │ ├── correlation_plots.py
│ │ └── helper_functions.py
│ └── models
│ ├── train_model.py
│ └── evaluate_model.py
│
├── main.py
├── requirements.txt
└── README.md
```

## DATASET

The dataset used in this project is the Titanic dataset, which contains information about passengers aboard the RMS Titanic.

Key variables include:

- Passenger Class
- Sex
- Age
- Fare
- Survival status

## EXPLORATORY DATA ANALYSIS

The EDA section explores relationships between survival and several passenger attributes.

Visualizations include:

### Survival Analysis
- Survival count
- Survival by gender
- Survival by passenger class

### Distribution Analysis
- Age distribution
- Age distribution by gender
- Age distribution by survival
- Fare distribution
- Boxplots for age and fare by survival

### Correlation Analysis
- Correlation heatmap
- Pairplot of numerical variables

These visualizations help identify patterns and relationships within the dataset.

## MACHINE LEARNING

A Logistic Regression model was implemented to predict passenger survival.

Features used in the model:

- Passenger Class
- Sex
- Age
- Fare
- SibSp
- Parch

The dataset was split into training and testing sets using an 80/20 ratio.

### MODEL EVALUATION

The model performance was evaluated using:

- Accuracy Score
- Confusion Matrix
- ROC Curve
- Feature Importance

The model achieved approximately 79–81% accuracy on the test dataset.

The ROC curve shows good classification performance with an AUC score typically above 0.80.

Feature importance analysis indicates that passenger sex and passenger class were the most influential factors in predicting survival.

## KEY INSIGHTS

- Female passengers had significantly higher survival rates than male passengers
- First-class passengers were more likely to survive than those in lower classes
- Higher ticket fares were associated with better survival outcomes
- Age had a smaller influence compared to gender and class

These findings align with historical accounts of the Titanic disaster.

## LIBRARIES USED

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn
- Jupyter Notebook

## HOW TO RUN THE PROJECT

1. Clone the repository

git clone <repository_url>

2. Install dependencies

pip install -r requirements.txt

3. Run the project

python main.py

