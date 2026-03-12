# Titanic EDA & Machine Learning Insights

This document summarizes the key findings from the exploratory data analysis and the machine learning model applied to the Titanic dataset.

## SURVIVAL INSIGHTS

- The dataset shows that most passengers did not survive the Titanic disaster.
- Gender played a major role in survival outcomes. Female passengers had a significantly higher survival rate compared to male passengers. This pattern aligns with the historical evacuation protocol commonly referred to as "women and children first".
- Passenger class was another strong factor. First-class passengers had a considerably higher survival rate than second- and third-class passengers. Third-class passengers experienced the lowest survival rates.
- When combining gender and class, the survival advantage becomes even clearer. Female passengers in higher classes had the highest probability of survival.

## DISTRIBUTION INSIGHTS

- Age distribution shows that most passengers were between 20 and 40 years old.
- The survival distribution by age suggests that younger passengers had a slightly higher survival probability compared to older passengers.
- Fare distribution reveals a strong skew toward lower ticket prices, meaning most passengers traveled with relatively inexpensive tickets.
- Passengers who paid higher fares (which generally correspond to higher classes) tended to have better survival outcomes.

## CORRELATION INSIGHTS

- The correlation heatmap indicates that passenger class, fare price, and survival status are related.
- Passenger class shows a negative correlation with survival, meaning that passengers in higher numerical classes (third class) were less likely to survive.
- Fare shows a positive correlation with survival, indicating that passengers with more expensive tickets had higher survival chances.
- While age has some relationship with survival, its influence appears weaker compared to gender and class.

## MACHINE LEARNING MODEL

A Logistic Regression model was trained to predict passenger survival based on the following features:

- Passenger Class (Pclass)
- Sex
- Age
- Fare
- Number of Siblings/Spouses aboard (SibSp)
- Number of Parents/Children aboard (Parch)

The dataset was split into training and testing sets using an 80/20 ratio.

### MODEL PERFORMANCE

- The model achieved an accuracy of approximately 79–81% on the test dataset.
- The confusion matrix shows that the model correctly classified the majority of passengers, identifying both survivors and non-survivors with reasonable accuracy.
- Most classification errors occurred when the model predicted survival for passengers who ultimately did not survive.

### ROC CURVE ANALYSIS

- The ROC curve evaluates the classification performance of the model across different probability thresholds.
- The model achieved an AUC score typically around 0.82–0.86, indicating good discrimination between survivors and non-survivors.
- This suggests that the model performs significantly better than random guessing.

### FEATURE IMPORTANCE

- Feature importance was derived from the Logistic Regression coefficients.
- The most influential feature in predicting survival was passenger sex. Being female strongly increased the probability of survival.
- Passenger class was the second most influential factor, with higher classes showing significantly better survival rates.
- Fare also contributed positively to survival probability, while age showed a smaller negative relationship.
- Overall, the model confirms many of the patterns observed during the exploratory data analysis.