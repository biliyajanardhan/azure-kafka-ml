import pickle
import numpy as np
from sklearn.linear_model import LogisticRegression

# Fake training data (3 features)
X = np.random.rand(500, 3)
y = (X.sum(axis=1) > 1.5).astype(int)

model = LogisticRegression()
model.fit(X, y)

with open("model.pkl", "wb") as f:
    pickle.dump(model, f)

print("✅ Model trained and saved as model.pkl")
