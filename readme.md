# SPAM SMS DETECTION

This is a machine learning project that predicts the **Message is spam or not**

Built with:
- Scikit-learn (`TF-IDF`, `Naive Bayes`)
- Streamlit for web UI
- Optional NLP enhancements using nltk

---

## 🚀 Demo

![alt text](image.png)
📌 Input: Message text 

📌 Output: Predicted spam or Non Spam

---

## 🔧 Features

- Input full **sms text**
- **TF-IDF vectorizer** + ML model (Naives Bayes )
- Streamlit UI for easy prediction
- Supports saving/loading `.pkl` models
- Clean UI with catchy subtitle
- Easily extensible with nltk

---

## 🧠 How it works

1. Clean the text data.
2. Vectorize using **TF-IDF**.
3. Train a **classification model** (e.g., `Naves Bayes`, etc.).
4. Predict the label based on new input.

---

## 📁 Project Structure

```
genre_classification/
├── spam_detection_model.pkl # Trained ML model
├── vectorizer.pkl  # to store vectorizer using tfidf
├── utils.py   # for other functions
├── app.py # Streamlit app
├── spam.csv  # training dataset
├── requirement.txt # All dependencies
└── README.md # This file
```

## ⚙️ Setup Instructions

### ✅ Step 1: Clone the Repo

```bash
git clone https://github.com/Anakvyas/Spam_Sms_Detection
cd Spam_Sms_Detection
```
### ✅ Step 2: Create Virtual Environment

```bash
python -m venv venv
source venv/bin/activate     # Linux/macOS
venv\Scripts\activate        # Windows

```
### ✅ Step 3: Install Requirements

```bash
pip install -r requirement.txt
```


### ✅ Step 4: Run the App


```bash
streamlit run app.py
```

### 🧪 Sample Input

Input_text : SIX chances to win CASH! From 100 to 20,000 pounds txt> CSH11 and send to 87575. Cost 150p/day, 6days, 16+ TsandCs apply Reply HL 4 info 

➡️ Predicted Genre: Spam


### 📄 License
This project is licensed under the MIT License.
