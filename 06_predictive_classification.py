
"""
06 - Predictive analysis (classification)
- Example using scikit-learn on cleaned data
- You must update TARGET variable to your classification column
"""
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report, accuracy_score
from sklearn.impute import SimpleImputer

TARGET = "target"  # <-- change to your target column name

def load():
    df = pd.read_csv("data/cleaned_data.csv")
    return df

def preprocess(df):
    df = df.dropna(subset=[TARGET])
    X = df.select_dtypes(include=['float','int']).drop(columns=[TARGET], errors='ignore').fillna(0)
    y = df[TARGET]
    return X, y

def train_model(X, y):
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    clf = RandomForestClassifier(n_estimators=100, random_state=42)
    clf.fit(X_train, y_train)
    y_pred = clf.predict(X_test)
    print("Accuracy:", accuracy_score(y_test, y_pred))
    print(classification_report(y_test, y_pred))
    return clf

if __name__ == "__main__":
    df = load()
    X,y = preprocess(df)
    model = train_model(X,y)
