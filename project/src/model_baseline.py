from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import accuracy_score, f1_score, classification_report
from data_pipeline import load_data, clean_data, split_data
from sklearn.preprocessing import OneHotEncoder
import pandas as pd

if __name__ == "__main__":
    # ===== Load & Clean & Split =====
    df = load_data()
    df = clean_data(df)
    X_train, X_val, X_test, y_train, y_val, y_test = split_data(df, target_column="DISEASE/TRAIT")

    # ===== Encode Categorical Features =====
    cat_cols = ["MAPPED_GENE", "CONTEXT", "REGION"]
    encoder = OneHotEncoder(handle_unknown='ignore', sparse=False)

    encoder.fit(pd.concat([X_train[cat_cols], X_val[cat_cols], X_test[cat_cols]]))

    X_train_encoded = pd.concat([
        pd.DataFrame(encoder.transform(X_train[cat_cols]), index=X_train.index),
        X_train.drop(columns=cat_cols)
    ], axis=1)

    X_test_encoded = pd.concat([
        pd.DataFrame(encoder.transform(X_test[cat_cols]), index=X_test.index),
        X_test.drop(columns=cat_cols)
    ], axis=1)

    # ===== Train Model =====
    model = DecisionTreeClassifier()
    model.fit(X_train_encoded, y_train)

    # ===== Predict & Evaluate =====
    y_pred = model.predict(X_test_encoded)

    print("Accuracy:", accuracy_score(y_test, y_pred))
    print("F1 Score:", f1_score(y_test, y_pred, average='weighted'))
    print("\nClassification Report:\n", classification_report(y_test, y_pred))
