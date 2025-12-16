import pandas as pd
from sklearn.preprocessing import LabelEncoder
from sklearn.tree import DecisionTreeClassifier
import joblib

data = pd.read_csv("fitness_data.csv")

le_goal = LabelEncoder()
le_activity = LabelEncoder()
le_workout = LabelEncoder()

data["goal"] = le_goal.fit_transform(data["goal"])
data["activity_level"] = le_activity.fit_transform(data["activity_level"])
data["workout_type"] = le_workout.fit_transform(data["workout_type"])

X = data[["age", "height", "weight", "bmi", "goal", "activity_level"]]
y = data["workout_type"]

model = DecisionTreeClassifier() 
model.fit(X, y)

joblib.dump(model, "fitness_model.pkl")
joblib.dump(le_goal, "goal_encoder.pkl")
joblib.dump(le_activity, "activity_encoder.pkl")
joblib.dump(le_workout, "workout_encoder.pkl")
