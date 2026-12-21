import pandas as pd
import numpy as np

#Creation of a Series from a numpy array

A = np.array([1, 2, 3, 4, 5])

S = pd.Series(A)

print(S)