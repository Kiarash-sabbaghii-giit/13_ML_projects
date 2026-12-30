<div align="center">

# 🧠 ML Hub — 13 Machine Learning Projects

[![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![Django](https://img.shields.io/badge/Django-5.x-092E20?style=for-the-badge&logo=django&logoColor=white)](https://www.djangoproject.com/)
[![Scikit-learn](https://img.shields.io/badge/scikit--learn-1.6-F7931E?style=for-the-badge&logo=scikitlearn&logoColor=white)](https://scikit-learn.org/)
[![XGBoost](https://img.shields.io/badge/XGBoost-2.x-FF6600?style=for-the-badge&logo=xgboost&logoColor=white)](https://xgboost.readthedocs.io/)
[![License](https://img.shields.io/badge/License-MIT-yellow?style=for-the-badge)](./LICENSE)
[![Status](https://img.shields.io/badge/Status-In%20Progress-brightgreen?style=for-the-badge)]()

<br>

**One Hub. Thirteen Projects.**

A single Django-powered platform showcasing **13 hands-on Machine Learning & Deep Learning projects** — from classic Iris classification to neural networks and transformers. Each project ships with a trained model, an interactive web UI, and a complete reproducible notebook pipeline.

<br>

[🚀 Live Demo](#) • [📚 Documentation](#) • [🧪 Projects](#-the-projects) • [⚙️ Tech Stack](#️-tech-stack)

</div>

---

<div align="left">

## 📖 Table of Contents

- [About This Project](#-about-this-project)
- [The 13-Project Vision](#-the-13-project-vision)
- [The ML Workflow](#-the-ml-workflow)
- [The Projects](#-the-projects)
- [Tech Stack](#️-tech-stack)
- [Project Structure](#-project-structure)
- [Setup & Installation](#-setup--installation)
- [Demo](#-demo)
- [Contributing](#-contributing)
- [License](#-license)

</div>

---

<div align="left">

## 🎯 About This Project

**ML Hub** is a personal journey through **13 Machine Learning and Deep Learning projects**, built on top of a single Django application. Instead of scattering notebooks across drives, every project lives under one roof — trained, serialized, deployed, and accessible through a clean, modern UI.

Each project is designed to be **end-to-end**:

- 📥 Load & explore data (EDA, visualization, correlation analysis)
- 🧹 Clean data (missing values, duplicates, outliers, irrelevant columns)
- ⚙️ Preprocess (scaling, encoding, balancing, feature engineering)
- 🧠 Train multiple models and tune hyperparameters
- ✅ Evaluate (cross-validation, confusion matrix, ROC-AUC, learning curves)
- 💾 Serialize with `joblib` / `pickle`
- 🌐 Serve live predictions through Django + SQLite

The goal is not just to **build models** — it is to **understand every step of the ML lifecycle** and ship something real.

</div>

---

<div align="left">

## 🌟 The 13-Project Vision

> **"1 = 13"** — One hub, one codebase, one consistent workflow — **13 projects**.

The platform brings together **13 completed projects** in one place. Every project follows the **same consistent pipeline**: a Django app, a trained model, and an interactive page in the hub.

### Current Progress

| Metric | Count |
|--------|-------|
| 🧪 Projects completed | **13** |
| 🌐 Domains covered | **ML · DL · NLP · CV · Data Science** |
| 🧠 Models trained | **50+** |
| 📊 Datasets used | **15+** |
| 🎯 Goal | **13** |

</div>

---

<div align="left">

## 🔬 The ML Workflow

Every single project in this hub follows the same rigorous workflow. This isn't just "fit and predict" — it's the **full data science lifecycle**.

### 1. 📥 Load & Get Data
Every project starts by loading data from a source:
- `sklearn.datasets` (Iris, Breast Cancer, etc.)
- CSV / Kaggle datasets (`pd.read_csv`)
- Kaggle Hub API

### 2. 🔍 Exploratory Data Analysis (EDA)
Before touching a model, we **understand the data**:
- Shape, dtypes, memory usage (`df.info()`)
- Summary statistics (`df.describe()`)
- Class distribution (`value_counts()`)
- Correlation matrix & heatmaps
- Pairplots, histograms, boxplots
- Feature vs target relationships

### 3. 🧹 Data Cleaning
Real data is messy. Every project handles:
- **Missing values** → `isna().sum()`, imputation (median / most_frequent)
- **Duplicates** → `duplicated().sum()`, removal
- **Outliers** → IQR / Z-score detection, treatment
- **Irrelevant columns** → drop IDs, names, leaked features
- **Renaming** → consistent, lowercase, snake_case columns
- **Type correction** → numeric, categorical, datetime

### 4. ⚙️ Data Preprocessing
The foundation of any good model:
- **Balancing** → `class_weight='balanced'`, SMOTE, resampling
- **Shuffling** → `train_test_split` with `stratify=y`
- **Scaling** → `StandardScaler`, `MinMaxScaler`, `RobustScaler`
- **Feature Extraction** → `TfidfVectorizer`, one-hot encoding, PCA
- **Feature Engineering** → domain-specific features, interactions
- **Train/Test Split** → stratified, reproducible (`random_state=42`)

### 5. 🧠 Model Training
For each project, **multiple models** are compared:
- Logistic Regression
- K-Nearest Neighbors
- Decision Tree
- Random Forest
- Extra Trees
- Gradient Boosting
- XGBoost
- Support Vector Machine (SVM)
- Naive Bayes
- Linear / Quadratic Discriminant Analysis
- Neural Networks (for DL projects)

### 6. 🎛️ Hyperparameter Tuning
Every model is tuned with:
- `GridSearchCV` — exhaustive search
- `RandomizedSearchCV` — faster exploration
- `StratifiedKFold` — cross-validation
- `scoring='roc_auc'` — the right metric for imbalanced data

### 7. 🛡️ Overfitting Prevention
- **Cross-validation** (k-fold)
- **Learning curves** (train vs validation)
- **Regularization** (L1 / L2, `C`, `alpha`)
- **Early stopping** (for boosting models)
- **Class balancing** (`class_weight`)
- **Pipeline** encapsulation (no data leakage)

### 8. ✅ Evaluation
Every project is evaluated on:
- Accuracy, Precision, Recall, F1-score
- ROC-AUC (for classification)
- R², MAE, RMSE (for regression)
- **Confusion matrix**
- **Classification report**
- **ROC curve**

### 9. 💾 Model Serialization
Models are saved as `.pkl` or `.joblib` files:
- `joblib.dump(model, 'model.pkl')`
- Stored inside each app's `ml/` folder
- Loaded at runtime via a `loader.py` module
- Cached in memory for speed

### 10. 🌐 Deployment (Django)
Every model is deployed as a **live web app**:
- Django view + URL + template
- REST API endpoint (`/api/predict/`)
- User authentication (SQLite)
- Prediction history per user
- Responsive UI with glassmorphism design

</div>

---

<div align="left">

## 🧪 The Projects

### Completed (13/13)

<table>
<tr>
<td width="50%">

### 🌷 01 · Iris Classification
Predict Iris flower species (Setosa, Versicolor, Virginica) from 4 morphometric features.

- **Task:** 3-class classification
- **Models:** KNN · Logistic Regression · XGBoost
- **Features:** 4 (sepal/petal length & width)
- **Dataset:** 150 samples · balanced
- **Result:** ~96% accuracy

</td>
<td width="50%">

### 🩺 02 · Diabetes Prediction
Predict diabetes risk from clinical measurements.

- **Task:** Binary classification
- **Model:** XGBoost (balanced)
- **Features:** 8 (glucose, BMI, insulin, age, …)
- **Preprocessing:** StandardScaler (internal)
- **Dataset:** 768 samples (Pima Indians)

</td>
</tr>
<tr>
<td>

### 📧 03 · Spam Detection
Classify SMS messages as spam or ham using NLP.

- **Task:** Binary text classification
- **Models:** Naive Bayes · Logistic Regression · Linear SVM
- **Preprocessing:** regex cleaning, emoji removal, TF-IDF
- **Dataset:** SMS Spam Collection
- **Output:** spam / ham

</td>
<td>

### 😊 04 · Persian Sentiment Analysis
Sentiment classification on Persian & Finglish comments.

- **Task:** Binary text classification
- **Model:** Logistic Regression (Pipeline)
- **Preprocessing:** Hazm normalizer, emoji removal, Finglish → Persian mapping
- **Classes:** happy(0) / sad(1)
- **Language:** Persian + Finglish

</td>
</tr>
<tr>
<td>

### 🩺 05 · Breast Cancer Detection
Diagnose breast cancer from 30 cell-nucleus measurements.

- **Task:** Binary classification
- **Model:** XGBoost
- **Features:** 30 (mean/error/worst measurements)
- **Dataset:** Wisconsin Breast Cancer (569 samples)
- **Classes:** malignant(0) / benign(1)

</td>
<td>

### 🍷 06 · Wine Classification
Predict wine quality class from 13 chemical properties.

- **Task:** 3-class classification
- **Model:** Logistic Regression Pipeline
- **Features:** 13 (alcohol, phenols, flavanoids, …)
- **Preprocessing:** StandardScaler
- **Classes:** Class 1 (low) / Class 2 (mid) / Class 3 (high)

</td>
</tr>
<tr>
<td>

### ❤️ 07 · Heart Disease Prediction
Predict cardiovascular risk from clinical measurements.

- **Task:** Binary classification
- **Models:** Logistic Regression · XGBoost
- **Features:** 11 raw → 18 after one-hot encoding
- **Preprocessing:** auto one-hot encoding (ChestPainType, RestingECG, ST_Slope)
- **Classes:** healthy(0) / disease(1)

</td>
<td>

### 📱 08 · Mobile Price Prediction
Predict phone price from hardware specifications.

- **Task:** Regression
- **Model:** KNN Regressor (Pipeline)
- **Features:** 12 (RAM, battery, camera, CPU, …)
- **Preprocessing:** SimpleImputer + StandardScaler
- **Output:** predicted price

</td>
</tr>
<tr>
<td>

### 👥 09 · Bank Customer Churn
Predict whether a bank customer will leave or stay.

- **Task:** Binary classification
- **Model:** Best pipeline (from 8-algorithm search)
- **Features:** 10 (credit score, age, balance, products, …)
- **Categorical:** Geography (France/Germany/Spain), Gender (Male/Female), Yes/No flags
- **Classes:** stayed(0) / churned(1)

</td>
<td>

### 📣 10 · Social Network Ads
Predict whether a user will purchase a product from social network ad data.

- **Task:** Binary classification
- **Model:** SVM (RBF kernel, tuned)
- **Features:** 3 (gender, age, salary)
- **Preprocessing:** StandardScaler + gender encoding
- **Classes:** not_purchased(0) / purchased(1)

</td>
</tr>
<tr>
<td>

### 🚢 11 · Titanic Survival
Predict passenger survival on the RMS Titanic.

- **Task:** Binary classification
- **Models:** Logistic Regression · Random Forest · XGBoost
- **Features:** Pclass, Sex, Age, SibSp, Parch, Fare, Embarked
- **Preprocessing:** missing value imputation, one-hot encoding
- **Classes:** died(0) / survived(1)

</td>
<td>

### 🛍️ 12 · Mall Customer Segmentation
Cluster mall customers by annual income and spending score.

- **Task:** Clustering (unsupervised)
- **Models:** K-Means · Hierarchical Clustering · DBSCAN
- **Features:** 2–3 (annual income, spending score, age)
- **Goal:** customer segmentation
- **Visualization:** elbow method, silhouette score, dendrogram

</td>
</tr>
<tr>
<td>

### 🧑‍🤝‍🧑 13 · Customer Segmentation (RFM)
Segment customers using RFM analysis (Recency, Frequency, Monetary).

- **Task:** Clustering + RFM analysis
- **Models:** K-Means · PCA + clustering
- **Features:** Recency, Frequency, Monetary value
- **Goal:** customer lifetime segmentation
- **Classes:** silver, gold, platinum, lost

</td>
</tr>
</table>

</div>

---

<div align="left">

## 🛠️ Tech Stack

<div align="center">

### Backend
![Python](https://img.shields.io/badge/Python-3.10+-3776AB?style=flat-square&logo=python&logoColor=white)
![Django](https://img.shields.io/badge/Django-5.x-092E20?style=flat-square&logo=django&logoColor=white)
![SQLite](https://img.shields.io/badge/SQLite-3.x-003B57?style=flat-square&logo=sqlite&logoColor=white)

### Machine Learning
![Scikit-learn](https://img.shields.io/badge/scikit--learn-1.6-F7931E?style=flat-square&logo=scikitlearn&logoColor=white)
![XGBoost](https://img.shields.io/badge/XGBoost-2.x-FF6600?style=flat-square&logo=xgboost&logoColor=white)
![NumPy](https://img.shields.io/badge/NumPy-2.x-013243?style=flat-square&logo=numpy&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-2.x-150458?style=flat-square&logo=pandas&logoColor=white)
![Joblib](https://img.shields.io/badge/Joblib-1.4-4B8BBE?style=flat-square)

### NLP
![NLTK](https://img.shields.io/badge/NLTK-3.8-154F5B?style=flat-square)
![Hazm](https://img.shields.io/badge/Hazm-Persian_NLP-006400?style=flat-square)
![Emoji](https://img.shields.io/badge/emoji-2.x-yellow?style=flat-square)

### Frontend
![HTML5](https://img.shields.io/badge/HTML5-E34F26?style=flat-square&logo=html5&logoColor=white)
![CSS3](https://img.shields.io/badge/CSS3-1572B6?style=flat-square&logo=css3&logoColor=white)
![JavaScript](https://img.shields.io/badge/JavaScript-F7DF1E?style=flat-square&logo=javascript&logoColor=black)
![Canvas](https://img.shields.io/badge/Canvas-2D-000000?style=flat-square)

### Tools
![Git](https://img.shields.io/badge/Git-F05032?style=flat-square&logo=git&logoColor=white)
![GitHub](https://img.shields.io/badge/GitHub-181717?style=flat-square&logo=github&logoColor=white)
![VS Code](https://img.shields.io/badge/VS_Code-007ACC?style=flat-square&logo=visual-studio-code&logoColor=white)

</div>

</div>

---



## 📂 Project Structure

```text
ml_projects_hub/
├── manage.py
├── requirements.txt
├── README.md
├── LICENSE
├── demo.gif
├── .env
├── .gitignore
├── db.sqlite3
├── ml_projects_hub/          # Django settings & URLs
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── accounts/                 # Auth (register / login / logout)
├── core/                     # Dashboard, Home, Sidebar, Context Processors
├── templates/                # Base templates, partials (icons, sidebar)
├── static/                   # CSS, JS, images
│   ├── css/main.css
│   └── js/particles.js, dashboard.js, …
│
├── iris/                     # Project 01
├── diabetes/                 # Project 02
├── spam/                     # Project 03
├── sentiment/                # Project 04
├── cancer/                   # Project 05
├── wine/                     # Project 06
├── heart/                    # Project 07
├── phone/                    # Project 08
├── churn/                    # Project 09
├── social_ads/               # Project 10
├── titanic/                  # Project 11
├── mall_customers/           # Project 12
└── rfm_segmentation/         # Project 13
Inside Each Project App
text
<project>/
├── __init__.py
├── admin.py
├── apps.py
├── models.py                 # Prediction history model
├── views.py                  # index + api_predict
├── urls.py
├── ml/
│   ├── __init__.py
│   ├── loader.py             # Load model, preprocess, predict
│   └── *.pkl / *.joblib      # Trained model(s)
└── templates/
    └── <project>/
        └── index.html
</div>
<div align="left">
🚀 Setup & Installation
Prerequisites
Python 3.10+

pip
```
Git (optional)

1. Clone & Enter
bash
git clone <your-repo-url>
cd ml_projects_hub
2. Create Virtual Environment
bash
python -m venv .venv
# Windows
.venv\Scripts\activate
# Linux / macOS
source .venv/bin/activate
3. Install Dependencies
bash
pip install -r requirements.txt
4. Configure Environment
Create .env in the project root:

env
DJANGO_SECRET_KEY=your-super-secret-key-here
DJANGO_DEBUG=True
DJANGO_ALLOWED_HOSTS=127.0.0.1,localhost
5. Run Migrations
bash
python manage.py makemigrations
python manage.py migrate
6. Create Admin User (optional)
bash
python manage.py createsuperuser
7. Run the Server
bash
python manage.py runserver
Open http://127.0.0.1:8000 🚀

</div>
<div align="center">
🎬 Demo
A quick walkthrough of ML Hub — the home page, project cards, and a live prediction.

https://./demo.gif

</div>
<div align="left">
🧠 What Makes This Different
Most ML portfolios are just notebooks. ML Hub is:

✅ A real product — not just code, but a deployed web app

✅ End-to-end — from raw CSV to live API

✅ Reproducible — every model is versioned and served

✅ Consistent — every project follows the same workflow

✅ Scalable — adding a new project takes minutes

✅ Documented — every project has an "About" section

✅ Interactive — users can test every model live

✅ Secure — user authentication, per-user history

</div>
<div align="left">
🤝 Contributing
This is a personal learning project, but suggestions and feedback are always welcome:

Fork the repository

Create a feature branch (git checkout -b feature/new-project)

Commit your changes (git commit -m 'Add project: Titanic')

Push to the branch (git push origin feature/new-project)

Open a Pull Request

</div>
<div align="left">
📜 License
This project is licensed under the MIT License — see the LICENSE file for details.

</div>
<div align="left">
🙏 Acknowledgments
scikit-learn — the foundation of everything

XGBoost — the powerhouse

Django — the web framework

UCI ML Repository — datasets

Kaggle — datasets & inspiration

</div>
<div align="center">
⭐ If you find this project useful, give it a star!
Made with ❤️ by Kiarsh

"One Hub. Thirteen Projects."

</div>
