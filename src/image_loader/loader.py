"""Utilities for loading medical images from disk."""

from pathlib import Path
from typing import Tuple

import cv2
import numpy as np

SUPPORTED_EXTENSIONS = {".png", ".jpg", ".jpeg"}


def load_image(image_path: str | Path) -> Tuple[np.ndarray, str]:
    """Load an image from disk and validate the file type.

    Parameters
    ----------
    image_path:
        Path to the image to load.

    Returns
    -------
    tuple[numpy.ndarray, str]
        A BGR image array and the resolved path string.
    """
    path = Path(image_path)
    if not path.exists():
        raise FileNotFoundError(f"Image not found: {path}")

    extension = path.suffix.lower()
    if extension not in SUPPORTED_EXTENSIONS:
        raise ValueError(
            f"Unsupported file format '{extension}'. Use PNG, JPG, or JPEG."
        )

    image = cv2.imread(str(path), cv2.IMREAD_COLOR)
    if image is None:
        raise ValueError(f"Unable to read image from path: {path}")

    return image, str(path.resolve())
