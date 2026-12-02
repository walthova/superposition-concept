import numpy as np
import pandas as pd

def monte_carlo_outcomes(trials=10000, mean=0.05, std=0.15, periods=12):
    """
    Simple Monte Carlo for compounded growth over periods.
    Returns a DataFrame with one column, final_multiplier.
    """
    rng = np.random.default_rng()
    shocks = rng.normal(loc=mean/periods, scale=std/np.sqrt(periods), size=(trials, periods))
    paths = (1 + shocks).cumprod(axis=1)
    final = paths[:, -1]
    df = pd.DataFrame({
        "final_multiplier": final
    })
    return df

if __name__ == "__main__":
    df = monte_carlo_outcomes()
    print(df.describe(percentiles=[0.1, 0.5, 0.9]).to_string())
