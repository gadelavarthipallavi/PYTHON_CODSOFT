# movie_genre_classification.py

# 1️⃣ Import libraries
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import classification_report, accuracy_score, confusion_matrix
import joblib

# 2️⃣ Load dataset
data = pd.read_csv('movies.csv')

# Basic cleaning: drop missing values
data.dropna(inplace=True)

print("Dataset preview:")
print(data.head())

# 3️⃣ Split data
X_train, X_test, y_train, y_test = train_test_split(
    data['plot'], data['genre'], test_size=0.2, random_state=42
)

# 4️⃣ Convert text to TF‑IDF features
vectorizer = TfidfVectorizer(stop_words='english', max_features=5000)
X_train_tfidf = vectorizer.fit_transform(X_train)
X_test_tfidf = vectorizer.transform(X_test)

# 5️⃣ Train classifier
model = LogisticRegression(max_iter=1000)
model.fit(X_train_tfidf, y_train)

# 6️⃣ Evaluate model
y_pred = model.predict(X_test_tfidf)
print("\nModel Accuracy:", accuracy_score(y_test, y_pred))
print("\nClassification Report:\n", classification_report(y_test, y_pred))

# Confusion Matrix Visualization
cm = confusion_matrix(y_test, y_pred)
plt.figure(figsize=(8,6))
sns.heatmap(cm, annot=True, fmt='d', cmap='Blues',
            xticklabels=model.classes_,
            yticklabels=model.classes_)
plt.title("Confusion Matrix")
plt.xlabel("Predicted")
plt.ylabel("Actual")
plt.show()

# 7️⃣ Save model and vectorizer
joblib.dump(model, "movie_genre_model.pkl")
joblib.dump(vectorizer, "tfidf_vectorizer.pkl")
print("\nModel and vectorizer saved successfully!")

# 8️⃣ Predict new movie genre
def predict_genre(plot_summary):
    vec = vectorizer.transform([plot_summary])
    prediction = model.predict(vec)
    return prediction[0]

# Example usage
example_plot = "A young wizard attends a magical school and battles dark forces."
print("\nPredicted genre:", predict_genre(example_plot))

# 9️⃣ Interactive user input
while True:
    user_plot = input("\nEnter a movie plot (or type 'exit' to quit): ")
    if user_plot.lower() == 'exit':
        break
    print("Predicted genre:", predict_genre(user_plot))
