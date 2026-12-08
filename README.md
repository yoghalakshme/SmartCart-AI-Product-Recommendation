# 🛒 SmartCart – AI Product Recommendation System

## 📌 Project Overview

SmartCart is an AI-powered e-commerce web application that recommends products based on users' previous purchase history.

It uses **TF-IDF Vectorization** and **Cosine Similarity** to identify similar products and generate personalized recommendations.

## ✨ Features

- User Login System
- Product Listing with Images
- Shopping Cart
- Purchase Management
- Purchase History
- AI-Based Product Recommendations
- Personalized Recommendations for Different Users
- Purchase Analytics Dashboard
- Category-wise Spending Analysis
- SQLite Database Integration

## 🧠 AI / ML Techniques

- TF-IDF Vectorization
- Cosine Similarity
- Content-Based Filtering

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend Programming |
| Flask | Web Framework |
| SQLite | Database |
| Pandas | Data Processing |
| Scikit-learn | Machine Learning |
| HTML & CSS | Frontend |
| Matplotlib | Data Visualization |

## 📂 Project Structure

```text
Smartcart/
│
├── app.py
├── database.py
├── recommendation.py
├── smartcart.db
│
├── static/
│   └── images/
│
├── templates/
│   ├── login.html
│   ├── index.html
│   ├── cart.html
│   ├── history.html
│   └── analytics.html
│
└── README.md
```

## ⚙️ Installation and Execution

### 1. Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Navigate to Project Folder

```bash
cd Smartcart
```

### 3. Create Virtual Environment

```bash
python -m venv venv
```

### 4. Activate Virtual Environment

Windows:

```bash
venv\Scripts\activate
```

### 5. Install Dependencies

```bash
pip install flask pandas numpy scikit-learn matplotlib
```

### 6. Initialize Database

```bash
python database.py
```

### 7. Run Application

```bash
python app.py
```

Open in browser:

```text
http://127.0.0.1:5000
```

## 🤖 Recommendation Process

1. Retrieve user purchase history.
2. Extract product names, categories and descriptions.
3. Convert product features into TF-IDF vectors.
4. Calculate Cosine Similarity.
5. Rank products based on similarity scores.
6. Exclude already purchased products.
7. Display the top recommendations.

## 👩‍💻 Developed By

**Yoghalakshme B**

B.Tech – Artificial Intelligence and Data Science