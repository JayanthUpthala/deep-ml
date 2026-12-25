import numpy as np
from collections import Counter

def descriptive_statistics(data: list | np.ndarray) -> dict:
    """
    Calculate various descriptive statistics metrics for a given dataset.
    
    Args:
        data: data or numpy array of numerical values
    
    Returns:
        Dictionary containing mean, median, mode, variance, standard deviation,
        percentiles (25th, 50th, 75th), and interquartile range (IQR)
    """
    # Your code here
    arr = np.asarray(data, dtype=float)

    # Mode: smallest value among those with the highest frequency, cast to int
    counts = Counter(data)
    mode_val = int(min(counts.keys(), key=lambda x: (-counts[x], x)))

    q25, q50, q75 = np.percentile(arr, [25, 50, 75])

    return {
        "mean": float(np.mean(arr)),
        "median": float(np.median(arr)),
        "mode": mode_val,
        "variance": float(np.var(arr)),  # ddof=0 by default (population variance)
        "standard_deviation": float(np.std(arr)),  # ddof=0 by default
        "25th_percentile": float(q25),
        "50th_percentile": float(q50),
        "75th_percentile": float(q75),
        "interquartile_range": float(q75 - q25),
    }