from sklearn.ensemble import IsolationForest
import numpy as np

model = IsolationForest(contamination=0.1)

def train(X):
    model.fit(X)

def predict(x):
    return model.predict([x])[0]