# train_intent.py - toy training script to create a placeholder sklearn model
import joblib, os
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
import numpy as np

# synthetic data: feature is session_score (float), label 1 if converted
X = np.random.rand(1000,1) * 3.0  # scores 0..3
y = (X.ravel() > 1.2).astype(int)

clf = LogisticRegression()
clf.fit(X, y)
os.makedirs('models', exist_ok=True)
joblib.dump(clf, 'models/intent_model.joblib')
print('Saved toy model to models/intent_model.joblib')
