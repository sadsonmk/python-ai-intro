import numpy as np
epochs = 20000 # number of iterations

input_layer_size, hidden_layer_size, output_layer_size = 2, 3, 1
learning_rate = 0.1

input_values = [[0,0], [0,1], [1,0], [1,1]]
X = np.array(input_values)
y = np.array([[0], [1], [1], [0]])

w_hidden = np.random.uniform(size=(input_layer_size, hidden_layer_size))
w_output = np.random.uniform(size=(hidden_layer_size, output_layer_size))


def sigmoid(x): 
    return 1/(1+np.exp(-x))

def sigmoid_prime(x):
    return x * (1-x)

for epoch in range(epochs):
    # forward
    out_hidden = sigmoid(np.dot(X, w_hidden))
    output = np.dot(out_hidden, w_output)

    # calculate error
    error = y - output
    if epoch % 2000 == 0:
        print(f'error sum {sum(error)}')

    # backward
    dZ = error * learning_rate
    w_output += out_hidden.T.dot(dZ)
    dH = dZ.dot(w_output.T) * sigmoid_prime(out_hidden)
    w_hidden += X.T.dot(dH)

X_test = X[2]

out_hidden = sigmoid(np.dot(X_test, w_hidden))
print(np.round(np.dot(out_hidden, w_output)))