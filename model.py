import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import GridSearchCV
from sklearn.preprocessing import StandardScaler
# dataset
data = {
    "income":[20000,25000,30000,40000,50000,60000,70000,80000],
    "credit_score":[500,550,600,650,700,750,800,850],
    "age":[22,25,30,35,40,45,50,55],
    "previous_loans":[0,0,0,1,1,1,1,1],
    "loan_approved":[0,0,0,1,1,1,1,1]
}

df = pd.DataFrame(data)

# features and target
X = df[["income","credit_score","age","previous_loans"]]
y = df["loan_approved"]
 
rf = RandomForestClassifier()

param_grid = {
    "n_estimators": [5, 10, 20],
    "max_depth":[2, 4, 6]
}
grid = GridSearchCV(rf, param_grid, cv=5) 
# model
model = RandomForestClassifier(n_estimators=5)

grid.fit(X, y)


model = grid.best_estimator_


print("Best Parameters:", grid.best_params_)

print("\n--- loan approval system ---\n")

# user input
income = float(input("Enter income: "))
credit = float(input("Enter credit score: "))
age = float(input("Enter age: "))

prev = input("Previous loan (yes/no): ").lower()
previous_loans = 1 if prev == "yes" else 0

# prediction
prediction = model.predict([[income, credit, age, previous_loans]])

if prediction[0] == 1:
    print("✅ Loan Approved")
else:
    print("❌ Loan Rejected")

    