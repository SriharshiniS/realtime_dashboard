import numpy as np
from sklearn.linear_model import LogisticRegression

class ModelService:
    def __init__(self):
        self.model = LogisticRegression()
        self.train()

    def train(self):
        X = np.array([[1],[2],[3],[4],[5],[6],[7],[8]])
        y = np.array([0,0,0,0,1,1,1,1])
        self.model.fit(X, y)

    def predict(self, value):
        return self.model.predict([[value]])[0]