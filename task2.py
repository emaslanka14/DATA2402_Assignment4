import numpy as np

def compute_breathing_rate(signal, fs=40):
    """
    Compute breathing rate (breaths per minute) from a single breathing signal.
    Uses NumPy only.

    Parameters:
        signal : 1D NumPy array
        fs     : sampling frequency (default = 40 Hz)

    Returns:
        breathing_rate : float
    """
    signal = np.asarray(signal, dtype=float)

    # --- 1. Find local maxima -----------------------------------------
    # A point i is a maximum if:
    # signal[i] > signal[i-1] AND signal[i] > signal[i+1]
    # signal[1:-1] removes the first and last points, which cannot be maxima
    # signal [:-2] is the signal shifted left by 1
    # signal [2:] is the signal shifted right by 1

    is_peak = (signal[1:-1] > signal[:-2]) & (signal[1:-1] > signal[2:])
    peaks = np.where(is_peak)[0] + 1

    # Guard: need at least 2 peaks to get 1 interval
    if len(peaks) < 2:
        return np.nan

    # --- 2. Compute intervals between consecutive peaks ---------------
    intervals = np.diff(peaks)

    # --- 3. Convert to seconds ----------------------------------------
    interval_seconds = intervals / fs

    # --- 4. Average breath duration -----------------------------------
    avg_duration = interval_seconds.mean()

    # --- 5. Convert to breaths per minute ------------------------------
    breathing_rate = 60 / avg_duration

    return breathing_rate


