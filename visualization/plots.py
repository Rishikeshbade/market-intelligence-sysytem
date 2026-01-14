import matplotlib.pyplot as plt

def plot_signal(signal_series):
    downsampled = signal_series[::10]
    plt.plot(downsampled)
    plt.title("Market Sentiment Signal (Downsampled)")
    plt.show()
