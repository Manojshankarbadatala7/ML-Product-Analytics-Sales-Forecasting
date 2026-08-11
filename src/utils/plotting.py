"""
Common Plotting Utilities
"""

import matplotlib.pyplot as plt


def save_plot(filepath):
    """
    Save the current matplotlib figure and close it.
    """

    plt.tight_layout()
    plt.savefig(filepath)
    plt.close()