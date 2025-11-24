import pandas as pd
import joblib
from sklearn.model_selection import train_test_split
from sklearn.ensemble import HistGradientBoostingClassifier
from sklearn.pipeline import Pipeline

# Import the preprocessor you created
from preprocessing_transformer import ChurnPreprocessor

# ---------------------------
# 1. Load Data
# ---------------------------

churn = pd.read_csv("/Users/abhishekmohapatra/Desktop/Machine Learning/Real World Dataset/Churn_Modelling.csv")

# Drop unused columns
churn.drop(columns=["RowNumber", "CustomerId", "Surname"], inplace=True)

# ---------------------------
# 2. Split Data
# ---------------------------

X = churn.drop("Exited", axis=1)
y = churn["Exited"]

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

# ---------------------------
# 3. Train the Model
# ---------------------------

model = HistGradientBoostingClassifier(
    learning_rate=0.1,
    max_iter=300,
    class_weight="balanced",
    max_leaf_nodes=16,
    min_samples_leaf=2
)

# ---------------------------
# 4. Build the Pipeline
# ---------------------------

preprocessor = ChurnPreprocessor()

final_pipeline = Pipeline([
    ("preprocessor", preprocessor),
    ("model", model)
])

# Train full pipeline
final_pipeline.fit(X_train, y_train)

# ---------------------------
# 5. Save the Model Pipeline
# ---------------------------

joblib.dump(final_pipeline, "churn_pipeline.joblib")

print("\n🚀 Model exported successfully!")
print("Saved as: churn_pipeline.joblib")
