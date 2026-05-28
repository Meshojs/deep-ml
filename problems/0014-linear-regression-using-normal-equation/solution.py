import numpy as np
def linear_regression_normal_equation(X: list[list[float]], y: list[float]) -> list[float]:
	X = np.array(X)
	y = np.array(y)
	b = np.linalg.lstsq(X,y , rcond=None)
	theta = np.round(b[0])
	return theta
