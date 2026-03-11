import pandas as pd
import re
import pickle
import os

from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix


data = pd.read_csv("dataset/train.csv")


def clean_text(text):
    text = str(text).lower()
    text = re.sub(r"http\S+", "", text)
    text = re.sub(r"@\w+", "", text)
    text = re.sub(r"#\w+", "", text)
    text = re.sub(r"[^\u0B80-\u0BFFA-Za-z\s]", "", text)
    text = re.sub(r"\s+", " ", text).strip()
    return text


data["text"] = data["text"].apply(clean_text)

data = data.drop_duplicates()

data = data.dropna()


X_train, X_test, y_train, y_test = train_test_split(
    data["text"],
    data["severity"],
    test_size=0.25,
    random_state=42,
    stratify=data["severity"]
)


vectorizer = TfidfVectorizer(
    ngram_range=(1,4),
    max_features=20000,
    min_df=2
)


X_train_vec = vectorizer.fit_transform(X_train)
X_test_vec = vectorizer.transform(X_test)


model = LogisticRegression(
    max_iter=7000,
    class_weight="balanced",
    solver="lbfgs"
)


model.fit(X_train_vec, y_train)


y_pred = model.predict(X_test_vec)


print("Accuracy:", accuracy_score(y_test, y_pred))

print("\nClassification Report:\n")
print(classification_report(y_test, y_pred))

print("\nConfusion Matrix:\n")
print(confusion_matrix(y_test, y_pred))


os.makedirs("models", exist_ok=True)

pickle.dump(model, open("models/severity_model.pkl", "wb"))
pickle.dump(vectorizer, open("models/vectorizer.pkl", "wb"))
data = pd.read_csv("dataset/train.csv")

data = data[data["severity"].isin(["Normal","Medium","Offensive"])]

data = data.drop_duplicates()

data = data.dropna()
print("\nModel saved successfully!")