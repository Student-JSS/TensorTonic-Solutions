from collections import Counter
import numpy as np

def mean_median_mode(x: list) -> dict:
    """
    Returns a dictionary with mean, median, and mode.
    """
    # Write code here
    mean = np.mean(x)
    median = np.median(x)

    freq = Counter(x)
    max_freq = max(freq.values())

    mode = min(key for key, value in freq.items() if value == max_freq)

    return {
        "mean": float(mean),
        "median": float(median),
        "mode": float(mode),
    }