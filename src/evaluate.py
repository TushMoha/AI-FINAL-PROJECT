"""
evaluate.py
Evaluates model accuracy and prints classification reports.
"""

from sklearn.metrics import accuracy_score, classification_report

def evaluate_model(model, X_test, y_test):
    """
    Evaluates an ML model's performance on test data.

    Prints accuracy and full classification report.
    """
    predictions = model.predict(X_test)
    acc = accuracy_score(y_test, predictions)
    
    print("\nMODEL EVALUATION")
    print(f"Accuracy: {acc:.3f}")
    print("\nClassification Report:")
    print(classification_report(y_test, predictions))
