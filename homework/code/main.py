import matplotlib.pyplot as plt
import numpy as np


def exchange(Z, lamb):
    a = 1
    E = (5 * Z / (8 * a)) * np.exp(-2 * Z * lamb / a) * 27.211
    return E


def main():
    lambda_vals = np.linspace(0, 2, 200)
    plt.figure(figsize=(8, 6))
    z_fixed = [1, 2, 1.69]
    colors = ["red", "blue", "green", "purple"]
    for z, c in zip(z_fixed, colors):
        E_exch = exchange(z, lambda_vals)
        plt.plot(lambda_vals, E_exch, color=c, linewidth=2, label=f"$Z = {z}$")

    plt.xlabel("Lambda", fontsize=12)
    plt.ylabel("Energy (eV)", fontsize=12)
    plt.grid(True, linestyle=":", alpha=0.7)
    plt.legend()
    plt.show()

    return None


if __name__ == "__main__":
    main()
