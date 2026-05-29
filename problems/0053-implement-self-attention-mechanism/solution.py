import numpy as np
def softmax(x):
    z = []
    for i in range(len(x)):
        f = []
        row_exp_sum = np.sum(np.exp(x[i]))  
        for j in range(len(x[i])): 
            output = np.exp(x[i][j]) / row_exp_sum 
            f.append(output)
        z.append(f)  
    return np.array(z)

def self_attention(Q, K, V):
    """
    Compute scaled dot-product self-attention.
    
    Args:
        Q: Query matrix of shape (seq_len, d_k)
        K: Key matrix of shape (seq_len, d_k)
        V: Value matrix of shape (seq_len, d_v)
    
    Returns:
        Attention output of shape (seq_len, d_v)
    """
    d_k = K.shape[1]
    # Your code here
    A = (Q@K.T)/(np.sqrt(d_k))
    softmaxed = softmax(A)
    output = np.dot(softmaxed,V)

    return output

Q = np.array([[1, 0], [0, 1]])
K = np.array([[1, 0], [0, 1]])
V = np.array([[1, 2], [3, 4]])

output = self_attention(Q, K, V)
