import math

X = 2
weight1 = 0.1
bias1 = 1
weight2 = 0.2
bias2 = 0.5
target = 2
learning_rate = 0.1

# sigmoid activation function
def sigmoid(X):
    return 1 / (1 + math.exp(-X))

# derivative of sigmoid
def sigmoid_prime(X):
    return X * (1 - X)

# Training loop
epochs = 100
for epoch in range(epochs):
    # forward propagation layer 1
    z1 = X * weight1 + bias1
    out1 = sigmoid(z1)

    # layer 2
    z2 = out1 * weight2 + bias2
    y = sigmoid(z2)

    # compute loss
    Loss = (y - target)**2

    # backward propagation
    # gradients for layer 2
    dL_dy = 2 * (y- target)
    dy_dz2 = sigmoid_prime(z2)
    dz2_dw2 = out1
    dL_dw2 = dL_dy * dy_dz2 * dz2_dw2
    dL_db2 = dL_dy * dy_dz2 * 1

    # gradients for layer 1
    dz2_dout1 = weight2
    dout1_dz1 = sigmoid_prime(z1)
    dz1__dw1 = X
    dL_dw1 = dL_dy * dy_dz2 * dz2_dout1 * dout1_dz1 * dz1__dw1
    dL_db1 = dL_dy * dy_dz2 *dz2_dout1 * dout1_dz1 * 1

    weight2 = weight2 - learning_rate * dL_dw2
    bias2 = bias2 - learning_rate * dL_db2
    weight1 = weight1 - learning_rate * dL_dw1
    bias1 = bias1 - learning_rate * dL_db1

    print(f'Epoch {epoch + 1}, Loss: {Loss}, Output: {y}')