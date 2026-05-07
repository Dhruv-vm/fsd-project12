import pandas as pd
import re
import pickle
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score

# 1. CLEANING FUNCTION (The most important part to fix your bias)
def clean_text(text):
    text = str(text).lower()
    # Removes the "(Reuters) -" prefix found in real news
    text = re.sub(r'^.*?\(reuters\)\s*-\s*', '', text)
    # Removes standard "Reuters" mentions and URLs
    text = re.sub(r'reuters', '', text)
    text = re.sub(r'https?://\S+|www\.\S+', '', text)
    # Removes punctuation and special characters
    text = re.sub(r'[^\w\s]', '', text)
    return text

# 2. LOAD DATA
print("Loading datasets...")
fake = pd.read_csv("Fake.csv")
true = pd.read_csv("True.csv")

fake["label"] = 0
true["label"] = 1

# Combine and shuffle
data = pd.concat([fake, true]).sample(frac=1, random_state=42).reset_index(drop=True)

# 3. PREPROCESS
print("Cleaning text data (Removing 'Reuters' bias)...")
data["content"] = (data["title"] + " " + data["text"]).apply(clean_text)

X = data["content"]
y = data["label"]

# 4. SPLIT DATA
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# 5. VECTORIZE
# ngram_range(1,2) helps capture phrases like "fake news" or "is booming"
print("Vectorizing text...")
vectorizer = TfidfVectorizer(
    stop_words="english", 
    max_df=0.7, 
    ngram_range=(1, 2)
)

X_train_vec = vectorizer.fit_transform(X_train)
X_test_vec = vectorizer.transform(X_test)

# 6. TRAIN MODEL
# 'balanced' helps if your CSVs have a different number of rows
print("Training Logistic Regression model...")
model = LogisticRegression(max_iter=1000, class_weight='balanced')
model.fit(X_train_vec, y_train)

# 7. EVALUATE
y_pred = model.predict(X_test_vec)
print(f"✅ Accuracy: {accuracy_score(y_test, y_pred) * 100:.2f}%")

# 8. SAVE FILES
pickle.dump(model, open("model.pkl", "wb"))
pickle.dump(vectorizer, open("vectorizer.pkl", "wb"))
print("🚀 Files 'model.pkl' and 'vectorizer.pkl' are ready!")