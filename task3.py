import matplotlib.pyplot as plt
from task2 import compute_breathing_rate


def store_breaths_per_min(signals, subjects, fs=40):
    """
    Compute and store average breathing rates for all subjects.

    Parameters:
        signals : 2D NumPy array of shape (n_samples, n_subjects)
        subjects : Pandas DataFrame with subject information of equal length to the number of columns in `signals`
        fs : sampling frequency (default = 40 Hz)
    """
    if signals.ndim != 2:
        raise ValueError(f"`signals` must be a 2D array, but got shape {signals.shape}.")
    
    if signals.shape[1] != len(subjects):
        raise ValueError(
            f"Number of subjects in `signals` ({signals.shape[1]}) "
            f"does not match number of rows in `subjects` ({len(subjects)})."
        )
    
    for i in range(signals.shape[1]):
        breathing_rate = compute_breathing_rate(signals[:, i], fs)
        subjects.loc[i, "breaths_per_min"] = breathing_rate



def plot_subjects_age_breaths_per_min(subjects):
    """
    Plot breathing rate (breaths per minute) against age for each subject.

    Parameters:
        subjects : Pandas DataFrame with subject information, must contain 'age' and `breaths_per_min` columns
    """
    required = {"age", "breaths_per_min"}
    missing = required - set(subjects.columns)
    if missing:
        raise KeyError(
            f"Missing required column(s) in `subjects`: {sorted(missing)}. "
            f"Available columns: {list(subjects.columns)}"
        )

    if subjects.empty:
        raise ValueError("`subjects` DataFrame is empty; nothing to plot.")

    fig, ax = plt.subplots(figsize=(10, 6))
    try:
        ax.scatter(
            subjects["age"],
            subjects["breaths_per_min"],
            s=50,
            c="darkorange",
            edgecolors="white",
            linewidths=0.6,
            alpha=0.9,
        )
        ax.set_title("Breathing Rate vs. Age", fontsize=15, pad=12)
        ax.set_xlabel("Age (years)", fontsize=12)
        ax.set_ylabel("Breathing rate (breaths per minute)", fontsize=12)
        ax.tick_params(labelsize=11)
        ax.grid(True, linestyle="--", alpha=0.35)
        ax.spines[["top", "right"]].set_visible(False)

        fig.tight_layout()
        plt.show()
    except Exception:
        plt.close(fig)
        raise


# WRITTEN RESPONSE
# write your comments on the plot here

# Breathing rate displays a strong negative linear association with age.
# This is clear from the visible downward slant in the plot. 
# As age increases, breathing rate decreases.