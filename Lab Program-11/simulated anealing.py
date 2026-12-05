import math
import random

def objective(x):
    return x * x

x = random.uniform(-10, 10)
temperature = 100
cooling_rate = 0.95

while temperature > 0.001:

    new_x = x + random.uniform(-1, 1)

    delta = objective(new_x) - objective(x)

    if delta < 0:
        x = new_x

    elif random.random() < math.exp(-delta / temperature):
        x = new_x

    temperature = temperature * cooling_rate

print("Optimal solution:", round(x, 4))
print("Minimum value:", round(objective(x), 4))