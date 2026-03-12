from sklearn.metrics import accuracy_score, confusion_matrix, roc_curve, roc_auc_score
import seaborn as sns
import matplotlib.pyplot as plt
import pandas as pd


def evaluate_model(model, X_test, y_test):

    # Predictions
    predictions = model.predict(X_test)

    # Accuracy
    accuracy = accuracy_score(y_test, predictions)

    print(f"Model Accuracy: {accuracy:.2f}")

    # ------------------------
    # Confusion Matrix
    # ------------------------

    cm = confusion_matrix(y_test, predictions)

    sns.heatmap(
        cm,
        annot=True,
        fmt="d",
        cmap="Blues"
    )

    plt.title("Confusion Matrix")
    plt.xlabel("Predicted")
    plt.ylabel("Actual")

    plt.show()

    # ------------------------
    # ROC Curve
    # ------------------------

    probabilities = model.predict_proba(X_test)[:, 1]

    fpr, tpr, thresholds = roc_curve(y_test, probabilities)

    auc_score = roc_auc_score(y_test, probabilities)

    plt.plot(fpr, tpr, label=f"AUC = {auc_score:.2f}")
    plt.plot([0, 1], [0, 1], linestyle="--")

    plt.title("ROC Curve")
    plt.xlabel("False Positive Rate")
    plt.ylabel("True Positive Rate")
    plt.legend()

    plt.show()

    # ------------------------
    # Feature Importance
    # ------------------------

    feature_importance = pd.DataFrame({
        "Feature": X_test.columns,
        "Importance": model.coef_[0]
    })

    feature_importance = feature_importance.sort_values(
        by="Importance",
        key=abs,
        ascending=False
    )

    sns.barplot(
        data=feature_importance,
        x="Importance",
        y="Feature"
    )

    plt.title("Feature Importance (Logistic Regression)")
    plt.xlabel("Coefficient Value")
    plt.ylabel("Feature")

    plt.show()