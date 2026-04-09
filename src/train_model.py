import pandas as pd
from pathlib import Path
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix

DATA_PATH = "data/battle_results.csv"
OUTPUT_PATH = Path("data/feature_importance.csv")


def train():
    df = pd.read_csv(DATA_PATH)

    X = df.drop(columns=["winner", "p1_id", "p2_id"])
    y = df["winner"]

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42, stratify=y
    )

    model = RandomForestClassifier(
        n_estimators=200,
        random_state=42,
        max_depth=10,
        min_samples_split=10
    )
    model.fit(X_train, y_train)

    y_pred = model.predict(X_test)

    print("Accuracy:", accuracy_score(y_test, y_pred))
    print("\nConfusion Matrix:\n", confusion_matrix(y_test, y_pred))
    print("\nClassification Report:\n", classification_report(y_test, y_pred))

    # Feature importance
    feature_importance = pd.DataFrame({
        "feature": X.columns,
        "importance": model.feature_importances_
    }).sort_values("importance", ascending=False)

    print("\nFeature Importance:\n")
    print(feature_importance)

    #  SAVE TO CSV 
    feature_importance.to_csv(OUTPUT_PATH, index=False)
    print(f"\nSaved feature importance to: {OUTPUT_PATH}")

    return model, feature_importance


if __name__ == "__main__":
    train()