

import os
import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from sklearn.metrics import accuracy_score, f1_score, confusion_matrix
from xgboost import XGBClassifier


def run_ml_pipeline():
    print("🤖 Initializing Machine Learning Prediction Pipeline via XGBoost...")

    # 1. Load and Validate Dataset Existence
    csv_file = "match_data.csv"
    if not os.path.exists(csv_file):
        print(f"❌ Error: '{csv_file}' missing. Please run your Task 1 scraper first.")
        return

    df = pd.read_csv(csv_file)
    print(f"📋 Successfully loaded '{csv_file}' containing {df.shape[0]} structural rows.")

    # 2. Data Cleaning & Label Matrix Extraction
    df = df.dropna().reset_index(drop=True)

    # Target Logic: Binary label mapping (1 if Team 1 matches winning phrase text context)
    df['Team1_Win'] = df.apply(lambda row: 1 if row['Team 1'] in str(row['Match Result']) else 0, axis=1)

    # Initialize separate categorical encoders
    le_team = LabelEncoder()
    le_venue = LabelEncoder()

    # Fit unique across both Team columns to maintain standard coordinate indices
    all_teams = pd.concat([df['Team 1'], df['Team 2']]).unique()
    le_team.fit(all_teams)

    # Inject numeric transformations into feature vectors
    df['Team1_Enc'] = le_team.transform(df['Team 1'])
    df['Team2_Enc'] = le_team.transform(df['Team 2'])
    df['Venue_Enc'] = le_venue.fit_transform(df['Venue'])

    # Isolate Feature space (X) and ground truth matrix (y)
    X = df[['Team1_Enc', 'Team2_Enc', 'Venue_Enc']]
    y = df['Team1_Win']

    # 3. Stratified Split Partitioning (Maintains matching class density balances)
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.3, random_state=42, stratify=y
    )

    # 4. XGBoost Classifier Modeling & Execution
    model = XGBClassifier(
        n_estimators=15,
        max_depth=2,
        learning_rate=0.1,
        eval_metric='logloss',
        random_state=42
    )
    model.fit(X_train, y_train)

    # 5. Prediction Generation & Performance Auditing
    y_pred = model.predict(X_test)

    acc = accuracy_score(y_test, y_pred)
    f1 = f1_score(y_test, y_pred, average='binary', zero_division=0)
    cm = confusion_matrix(y_test, y_pred)

    # 6. Streamlined Standard Metrics Terminal Summary Output
    print("\n=========================================")
    print("📊 MODEL EVALUATION METRICS (XGBOOST)")
    print("=========================================")
    print(f"Accuracy Score : {acc * 100:.2f}%")
    print(f"F1 Score       : {f1:.4f}")
    print("\nConfusion Matrix Layout:")
    print(cm)
    print("=========================================")
    print(f"\n📝 Performance Verified — Accuracy: {acc:.2f} | F1-Score: {f1:.2f}")


if __name__ == "__main__":
    run_ml_pipeline()