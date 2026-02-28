from sklearn.ensemble import IsolationForest
import numpy as np

class AnomalyModel:
    def __init__(self):
        self.model = IsolationForest(contamination=0.15)
        self.trained = False

    def train(self, data):
        X = np.array(data)
        self.model.fit(X)
        self.trained = True

    def predict(self, features):
        X = np.array([features])
        score = self.model.decision_function(X)[0]
        return score