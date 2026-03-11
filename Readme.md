# 🧠 Credit Card Fraud Detection

A **Machine Learning powered application** built with **Python** that predicts whether a credit card transaction is **Legitimate** or **Fraudulent** using transaction features from the Credit Card Fraud Detection dataset.

The application integrates a trained **XGBoost machine learning model** with a lightweight Python predictor and provides a simple interface where users can enter transaction features and get prediction results with probability.

---

# 🚀 Features

* Predict **Credit Card Transaction Type**
* Built with **Python**
* Uses **Machine Learning Model (XGBoost)**
* Displays **Prediction Probability**
* Easy to run locally

---

# 🧬 Dataset

This project uses the **Credit Card Fraud Detection Dataset**.

The dataset contains **30 numerical features** extracted from transaction data:

Examples of features:

* Time
* V1 ... V28 (PCA components)
* Amount

Target Classes:

* **Legitimate (0)** → Non-Fraudulent
* **Fraudulent (1)** → Fraud

## Dataset

The dataset is not included in this repository due to GitHub file size limits.

You can download the dataset from:
https://www.kaggle.com/datasets/mlg-ulb/creditcardfraud

After downloading, place `creditcard.csv` inside the `data/` directory.

---

# 🏗️ Project Architecture

Application flow:

```
User (Python)
      │
      ▼
Input Features (Predictor.py)
      │
      ▼
Prediction Function (predict_transaction)
      │
      ▼
Scaler (scaler.pkl)
      │
      ▼
Trained ML Model (model.pkl)
      │
      ▼
Prediction Result + Probability
      │
      ▼
Result Displayed to User
```

---

# 📁 Project Structure

```
CREDIT-CARD-FRAUD
│
├── Predictor.py
├── main.ipynb
├── requirements.txt
│
├── creditcard.csv
├── model.pkl
└── scaler.pkl
```

---

# ⚙️ Installation

### 1️⃣ Clone the repository

```
git clone https://github.com/BenyaminSaeediSE/credit-card-fraud-detection.git
```

### 2️⃣ Go to project folder

```
cd CREDIT-CARD-FRAUD
```

### 3️⃣ Create virtual environment

```
python -m venv .venv
```

### 4️⃣ Activate virtual environment

Windows:

```
.\.venv\Scripts\activate
```

Mac/Linux:

```
source .venv/bin/activate
```

### 5️⃣ Install dependencies

```
pip install -r requirements.txt
```

---

# 🧠 Machine Learning Model

Model Used:

```
XGBoost Classifier
```

Features:

```
30 Transaction Features
```

Output:

```
0 → Legitimate
1 → Fraudulent
```

The trained model is stored in:

```
model.pkl
```

---

# 🧪 Training Notebook

Training and evaluation are performed in:

```
main.ipynb
```

The notebook:

* Loads data from `creditcard.csv`
* Preprocesses features (scaling)
* Trains an XGBoost classifier
* Evaluates performance (F1-score / ROC-AUC / confusion matrix)
* Saves the trained model and scaler (`model.pkl`, `scaler.pkl`)

---

# 🧰 Tech Stack

Programming Language

* Python

Machine Learning

* XGBoost
* Scikit-learn
* NumPy
* Pandas

Development

* Jupyter Notebook

---

# 👨‍💻 Author

Benyamin Saeedi Kakhky

Machine Learning & Python Developer