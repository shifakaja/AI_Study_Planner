
from sklearn.ensemble import RandomForestClassifier

# Sample training data
# Features:
# days_left, completion_percentage, study_hours, difficulty

X = [
    [30, 90, 25, 1],
    [20, 85, 20, 1],
    [15, 80, 18, 2],
    [10, 90, 15, 1],
    [25, 75, 20, 2],
    [5, 20, 3, 3],
    [3, 30, 2, 3],
    [7, 25, 4, 2],
    [2, 15, 1, 3],
    [5, 40, 5, 2],
    [15, 50, 10, 2],
    [12, 60, 12, 1],
    [20, 45, 8, 3],
    [10, 55, 10, 2],
    [7, 65, 12, 1],
    [30, 35, 5, 3],
    [25, 95, 25, 3],
    [4, 85, 20, 2],
    [14, 20, 2, 3],
    [8, 75, 15, 1],
    [18, 70, 14, 2],
    [6, 50, 8, 3],
    [21, 30, 4, 3],
    [9, 80, 16, 2]
]

# Labels:
# 0 = Low Risk
# 1 = Medium Risk
# 2 = High Risk

y = [
    0, 0, 0, 0, 0,
    2, 2, 2, 2, 2,
    1, 1, 1, 1, 1,
    2, 0, 0, 2, 0,
    1, 1, 2, 0
]

# Train ML model
model = RandomForestClassifier(
    n_estimators=100,
    random_state=42
)

model.fit(X, y)


def predict_risk(days_left, completion, study_hours, difficulty):

    difficulty_values = {
        "Easy": 1,
        "Medium": 2,
        "Hard": 3
    }

    difficulty_number = difficulty_values[difficulty]

    prediction = model.predict([[
        days_left,
        completion,
        study_hours,
        difficulty_number
    ]])

    risk_levels = {
        0: "Low Risk",
        1: "Medium Risk",
        2: "High Risk"
    }

    return risk_levels[prediction[0]]
