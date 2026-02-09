"""Closed-form KL(N(mu, sigma^2) || N(0, 1)) vs a Monte Carlo estimate -- the VAE regulariser."""
import math
import random


def kl_closed(mu, sigma):
    return 0.5 * (sigma ** 2 + mu ** 2 - 1 - 2 * math.log(sigma))


def log_normal(x, mu, sigma):
    return -0.5 * math.log(2 * math.pi * sigma ** 2) - (x - mu) ** 2 / (2 * sigma ** 2)


def kl_monte_carlo(mu, sigma, n=100_000):
    total = 0.0
    for _ in range(n):
        z = mu + sigma * random.gauss(0, 1)  # reparameterisation trick
        total += log_normal(z, mu, sigma) - log_normal(z, 0, 1)
    return total / n


if __name__ == "__main__":
    random.seed(0)
    for mu, sigma in ((0.0, 1.0), (1.0, 0.5), (-2.0, 2.0)):
        print(f"mu={mu:+.1f} sigma={sigma}: closed={kl_closed(mu, sigma):.4f}  mc={kl_monte_carlo(mu, sigma):.4f}")
