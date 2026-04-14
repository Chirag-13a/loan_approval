# Loan Approval Prediction System

A simple Machine Learning project that predicts whether a loan application should be approved based on applicant details using a **Random Forest Classifier** with **GridSearchCV Hyperparameter Tuning**.

---

## 🚀 Features

* Predicts loan approval based on:

  * Income
  * Credit Score
  * Age
  * Previous Loan History
* Uses **Random Forest Classifier**
* Optimizes model using **GridSearchCV**
* Simple command-line user input interface

---

## 🛠 Technologies Used

* Python
* Pandas
* Scikit-learn

---

## 📂 Dataset Used

Sample manually created dataset:

| Income | Credit Score | Age | Previous Loans | Loan Approved |
| ------ | ------------ | --- | -------------- | ------------- |
| 20000  | 500          | 22  | 0              | 0             |
| 25000  | 550          | 25  | 0              | 0             |
| 30000  | 600          | 30  | 0              | 0             |
| 40000  | 650          | 35  | 1              | 1             |
| 50000  | 700          | 40  | 1              | 1             |
| 60000  | 750          | 45  | 1              | 1             |
| 70000  | 800          | 50  | 1              | 1             |
| 80000  | 850          | 55  | 1              | 1             |

---

## ⚙️ Project Workflow

1. Create dataset using Pandas DataFrame
2. Define features and target variable
3. Train Random Forest Classifier
4. Tune hyperparameters using GridSearchCV
5. Take user input from terminal
6. Predict loan approval result

---

## 🔍 Hyperparameter Tuning

The model is optimized using:

```python
param_grid = {
    "n_estimators": [5, 10, 20],
    "max_depth": [2, 4, 6]
}
```

---

## ▶️ How to Run

### 1. Clone Repository

```bash
git clone https://github.com/Chirag-13a/loan_approval.git
cd loan_approval
```

### 2. Install Dependencies

```bash
pip install pandas scikit-learn
```

### 3. Run Project

```bash
python model.py
```

---

## 📸 Example Output

```bash
Best Parameters: {'max_depth': 2, 'n_estimators': 10}

--- loan approval system ---

Enter income: 50000
Enter credit score: 720
Enter age: 30
Previous loan (yes/no): yes

✅ Loan Approved
```

---

## 📌 Future Improvements

* Integrate real-world dataset
* Add model accuracy and performance metrics
* Deploy using Flask / Streamlit
* Build Web Interface for user interaction
* Add Data Visualization Dashboard

---

## 👨‍💻 Author

**Chirag Agarwal**

GitHub: https://github.com/Chirag-13a
