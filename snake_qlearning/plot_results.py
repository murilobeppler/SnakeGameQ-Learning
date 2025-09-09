import matplotlib.pyplot as plt

def plot_scores(scores):
    plt.plot(scores, label="Recompensa")
    plt.xlabel("Episódio")
    plt.ylabel("Recompensa")
    plt.legend()
    plt.show()
