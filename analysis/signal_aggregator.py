import numpy as np

def aggregate_signal(tfidf_matrix, engagement):
    sentiment = tfidf_matrix.mean(axis=1).A1
    weighted = sentiment * np.log1p(engagement)

    return {
        "composite_signal": weighted.mean(),
        "confidence_interval": weighted.std()
    }
