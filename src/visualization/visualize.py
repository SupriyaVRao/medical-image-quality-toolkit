"""Create before/after visualization plots for image analysis."""

from pathlib import Path
from typing import Any

import cv2
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np


def save_comparison_plot(
    original_image: np.ndarray,
    processed_image: np.ndarray,
    output_path: str | Path,
    title: str = "Image Quality Comparison",
) -> str:
    """Save a side-by-side comparison figure to disk."""
    output_path = Path(output_path)
    output_path.parent.mkdir(parents=True, exist_ok=True)

    fig, axes = plt.subplots(1, 2, figsize=(10, 5))
    axes[0].imshow(cv2.cvtColor(original_image, cv2.COLOR_BGR2RGB))
    axes[0].set_title("Before")
    axes[0].axis("off")

    axes[1].imshow(cv2.cvtColor(processed_image, cv2.COLOR_BGR2RGB))
    axes[1].set_title("After")
    axes[1].axis("off")

    fig.suptitle(title)
    fig.tight_layout()
    fig.savefig(output_path, dpi=150, bbox_inches="tight")
    plt.close(fig)
    return str(output_path.resolve())


def save_histogram_plot(
    histogram_data: dict[str, Any],
    output_path: str | Path,
    title: str = "Color Histograms",
) -> str:
    """Save a histogram chart for the image channels."""
    output_path = Path(output_path)
    output_path.parent.mkdir(parents=True, exist_ok=True)

    fig, ax = plt.subplots(figsize=(8, 4))
    for channel_name, values in histogram_data.items():
        ax.plot(values, label=channel_name.capitalize(), linewidth=1.2)

    ax.set_title(title)
    ax.set_xlabel("Intensity")
    ax.set_ylabel("Frequency")
    ax.set_xlim(0, 255)
    ax.legend()
    fig.tight_layout()
    fig.savefig(output_path, dpi=150, bbox_inches="tight")
    plt.close(fig)
    return str(output_path.resolve())
