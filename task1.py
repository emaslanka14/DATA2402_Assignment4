import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

### Part a):
def import_data():
    """
    Import the breathing signals and subject information.

    Returns:
        signals : 2D NumPy array of shape (n_samples, n_subjects)
        subjects : Pandas DataFrame with subject information
    """
    signals = np.load("data/breathing_signals.npy")     
    subjects = pd.read_csv("data/subject_info.csv")
    return signals, subjects

def part_a():
    signals, subjects = import_data()
    t = np.arange(signals.shape[0]) / 40            

    # Randomly select three different subjects (column indices)
    rng = np.random.default_rng()
    chosen = rng.choice(signals.shape[1], size=3, replace=False)

    # Different color and line style for each subplot
    colors = ["red", "blue", "green"]
    styles = ["-", "--", "-."]

    fig, axes = plt.subplots(nrows=3, ncols=1, figsize=(12, 10))

    for ax, idx, color, style in zip(axes, chosen, colors, styles):
        subj_id = subjects.loc[idx, 'subject_id']            
        age = subjects.loc[idx, "age"]          

        ax.plot(t, signals[:, idx], color=color, linestyle=style, linewidth=2)
        ax.set_title(f"{subj_id} — Age {age}", fontsize=16)
        ax.set_xlabel("Time (s)", fontsize=14)
        ax.set_ylabel("Breathing signal", fontsize=14)
        ax.tick_params(labelsize=12)
        ax.grid(alpha=0.3)

    plt.tight_layout()
    plt.show()

### Part b)
def part_b():
    signals, subjects = import_data()
    ages = subjects['age']

    fig, axes = plt.subplots(nrows=1, ncols=3, figsize=(18, 5))

    axes[0].plot(np.arange(1, len(ages) +1), ages, color='blue', linewidth=2)
    axes[0].set_title('Age Distribution - Line Plot', fontsize=16)
    axes[0].set_xlabel('Subject ID', fontsize=14)
    axes[0].set_ylabel('Age', fontsize=14)

    axes[1].boxplot(ages)
    axes[1].set_title('Age Distribution - Box Plot', fontsize=16)
    axes[1].set_xlabel('All subjects', fontsize=14)
    axes[1].set_ylabel('Age', fontsize=14)
    axes[1].set_xticks([])

    axes[2].hist(ages, bins=10, color='green')
    axes[2].set_title('Age Distribution - Histogram', fontsize=16)
    axes[2].set_xlabel('Age', fontsize=14)
    axes[2].set_yticks([5, 10, 15, 20])
    axes[2].set_ylabel('Number of subjects', fontsize=14)

    plt.show()

# WRITTEN RESPONSE
# write your analysis of the age distribution plots here

# The best representation of age distribution is the histogram. The histogram helps 
# to visualize the shape of the distribution by seeing the number of observations in each
# age interval. The histogram is also the easiest plot to interpret for someone without 
# underlying context of the data. 