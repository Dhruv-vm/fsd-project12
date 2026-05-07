📰 Fake News Detection System

📌 Overview

This project is a Machine Learning-based Fake News Detection Web Application that classifies news articles as Real or Fake using Natural Language Processing (NLP).

It is built using a Flask backend, MongoDB database, and a simple HTML frontend, providing fast and accurate predictions through a user-friendly interface.

---

🚀 Features

- 🔍 Detects whether news is Fake or Real
- ⚡ Fast predictions using trained ML model
- 🌐 Web-based interface using Flask
- 📊 NLP processing using TF-IDF
- 🗄️ Stores user queries and results in MongoDB

---

🛠️ Tech Stack

- Backend: Python, Flask
- Machine Learning: Scikit-learn
- NLP: TF-IDF Vectorization
- Frontend: HTML, CSS
- Database: MongoDB

---

📁 Project Structure

FAKE-NEWS/
│
├── backend/
│   ├── app.py
│   ├── model.py
│   ├── model.pkl
│   └── vectorizer.pkl
│
├── data/
│   ├── Fake.csv
│   └── True.csv
│
├── templates/
│   └── index.html
│
├── README.md
└── .gitignore

---

📊 Model Details

- Algorithm Used: Logistic Regression / Naive Bayes
- Vectorization: TF-IDF
- Dataset: Fake and Real News Dataset

---

▶️ How to Run the Project

1. Clone the Repository

git clone https://github.com/your-username/fake-news-detector.git
cd fake-news-detector

2. Install Dependencies

pip install -r requirements.txt

3. Setup MongoDB

- Install MongoDB locally or
- Use MongoDB Atlas (cloud)

Update your connection string in "app.py":

client = MongoClient("your-mongodb-connection-string")

---

4. Run the Application

python app.py

5. Open in Browser

http://127.0.0.1:5000/

---

⚠️ Important Note

Due to GitHub file size limits, the following files may not be included:

- "model.pkl"
- "vectorizer.pkl"
- Dataset files ("Fake.csv", "True.csv")

You can:

- Train the model again using "model.py", or
- Add your own dataset and model files

---

📷 Output

- Enter news text
- Get prediction: Fake or Real

---

🔮 Future Enhancements

- 🔐 User authentication system
- 📱 Responsive UI improvements
- 🤖 Deep Learning models (LSTM, BERT)
- ☁️ Deployment on cloud (Render / AWS)

---

👨‍💻 Author

Likhil C

---

⭐ Acknowledgment

- Kaggle Fake News Dataset
- Scikit-learn Documentation
