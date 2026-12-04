import numpy as np
def match(taste, movie):
    taste = np.array(taste)
    movie = np.array(movie)

    res = taste @ movie
    return res

match([2, -1, 0, 1] , [1, 0, 0, 0])
