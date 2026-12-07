import numpy as np
import copy
import math

# DO NOT CHANGE SEED
np.random.seed(42)

# DO NOT CHANGE LAYER CLASS
class Layer(object):

    def set_input_shape(self, shape):
        self.input_shape = shape

    def layer_name(self):
        return self.__class__.__name__

    def parameters(self):
        return 0

    def forward_pass(self, X, training):
        raise NotImplementedError()

    def backward_pass(self, accum_grad):
        raise NotImplementedError()

    def output_shape(self):
        raise NotImplementedError()

# Your task is to implement the Dense class based on the above structure
class Dense(Layer):
    def __init__(self, n_units, input_shape=None):
        self.layer_input = None
        self.input_shape = input_shape
        self.n_units = n_units
        self.trainable = True
        self.W = None
        self.w0 = None

    def initialize(self, optimizer):
        # Initialize weights W, biases w0, and optimizers
        limit = 1 / np.sqrt(self.input_shape[0])
        shape = (self.input_shape[0], self.n_units)
        self.W = np.random.uniform(-limit , limit , shape)
        self.w0 = np.zeros((1 , self.n_units))

        self.Wopt = copy.deepcopy(optimizer)
        self.w0opt = copy.deepcopy(optimizer)


    def parameters(self):
        return self.W.size + self.w0.size

    def forward_pass(self, X, training=True):
        # Compute and return the forward pass
        if training:
            self.cache = X
        return X@self.W + self.w0

    def backward_pass(self, accum_grad):
        dx = accum_grad @ self.W.T

        if self.trainable:
            dw = self.cache.T @ accum_grad
            dw0 = np.sum(accum_grad, axis=0, keepdims=True)

            self.W = self.Wopt.update(self.W, dw)
            self.w0 = self.w0opt.update(self.w0, dw0)

        return dx

    def output_shape(self):
        return (self.n_units,)
