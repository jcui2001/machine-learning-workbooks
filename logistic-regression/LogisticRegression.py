import numpy
import pandas

class LogisticRegression:
    
    def __init__(self, n, weights):
        self.weights = weights
        self.n = n