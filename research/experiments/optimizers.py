"""SGD vs momentum vs Adam on an ill-conditioned quadratic f(x, y) = (x^2 + 100 y^2) / 2."""
import math


def grad(x, y):
    return x, 100 * y


def loss(x, y):
    return 0.5 * (x * x + 100 * y * y)


def sgd(steps, lr=0.009):
    x, y = 1.0, 1.0
    for _ in range(steps):
        gx, gy = grad(x, y)
        x, y = x - lr * gx, y - lr * gy
    return loss(x, y)


def momentum(steps, lr=0.009, beta=0.9):
    x, y, vx, vy = 1.0, 1.0, 0.0, 0.0
    for _ in range(steps):
        gx, gy = grad(x, y)
        vx, vy = beta * vx + gx, beta * vy + gy
        x, y = x - lr * vx, y - lr * vy
    return loss(x, y)


def adam(steps, lr=0.05, b1=0.9, b2=0.999, eps=1e-8):
    p, m, v = [1.0, 1.0], [0.0, 0.0], [0.0, 0.0]
    for t in range(1, steps + 1):
        g = grad(*p)
        for i in range(2):
            m[i] = b1 * m[i] + (1 - b1) * g[i]
            v[i] = b2 * v[i] + (1 - b2) * g[i] ** 2
            m_hat = m[i] / (1 - b1 ** t)  # bias correction
            v_hat = v[i] / (1 - b2 ** t)
            p[i] -= lr * m_hat / (math.sqrt(v_hat) + eps)
    return loss(*p)


if __name__ == "__main__":
    print(f"{'steps':>5} {'sgd':>10} {'momentum':>10} {'adam':>10}")
    for steps in (10, 50, 200):
        print(f"{steps:>5} {sgd(steps):10.2e} {momentum(steps):10.2e} {adam(steps):10.2e}")
