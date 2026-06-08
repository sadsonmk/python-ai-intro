import math
X = 0.3
weight = 0.3
bias = 2
target = 8
learning_rate = 0.01

epochs = 500
for epoch in range(epochs):
    # Forward pass (no sigmoid)
    y = weight * X + bias
    loss = (y - target) ** 2
    
    # Backward pass
    dL_dy = 2 * (y - target)  # Gradient of loss w.r.t. output
    dy_dw = X                 # Gradient of y w.r.t. weight
    dy_db = 1                 # Gradient of y w.r.t. bias
    dL_dw = dL_dy * dy_dw
    dL_db = dL_dy * dy_db

    # Update weights and bias
    weight = weight - learning_rate * dL_dw
    bias = bias - learning_rate * dL_db

    print(f'Epoch {epoch + 1}, Loss: {loss}, Output: {y}')