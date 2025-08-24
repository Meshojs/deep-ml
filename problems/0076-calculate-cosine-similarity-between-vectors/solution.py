
import numpy as np

def cosine_similarity(v1, v2):
    v1 = np.array(v1)
    v2 = np.array(v2)

    x = np.dot(v1 , v2)
    y_one = np.linalg.norm(v1)
    y_two = np.linalg.norm(v2)
    

    result = x/(y_one*y_two)  
 
    return round(result,3)
    

