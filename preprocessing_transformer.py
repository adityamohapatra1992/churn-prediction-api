from sklearn.base import BaseEstimator, TransformerMixin
import pandas as pd

class ChurnPreprocessor(BaseEstimator, TransformerMixin):

    def __init__(self):
        # The model must always output these exact columns
        self.expected_cols = [
            'CreditScore', 'Gender', 'Age', 'Tenure', 'Balance', 'NumOfProducts',
            'HasCrCard', 'IsActiveMember', 'EstimatedSalary', 'Balance_to_salary',
            'Geography_Germany', 'Geography_Spain'
        ]

    def fit(self, X, y=None):
        # Nothing to learn here
        return self

    def transform(self, X):
        df = X.copy()

        # ----- 1. Gender Encoding -----
        df['Gender'] = df['Gender'].map({'Male': 1, 'Female': 0})

        # ----- 2. One Hot Encoding for Geography -----
        df = pd.get_dummies(df, columns=['Geography'], drop_first=True)

        # ----- 3. Feature engineering -----
        df['Balance_to_salary'] = round(df['Balance'] / df['EstimatedSalary'], 2)

        # ----- 4. Add missing OHE columns if needed -----
        for col in self.expected_cols:
            if col not in df:
                df[col] = 0

        # ----- 5. Return data in correct order -----
        return df[self.expected_cols]
