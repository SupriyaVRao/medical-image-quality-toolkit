"""Preprocessing steps for medical image quality analysis."""

from typing import Tuple

import cv2
import numpy as np


def resize_image(image: np.ndarray, target_size: tuple[int, int] | None = (512, 512)) -> np.ndarray:
    """Resize an image while preserving aspect ratio as much as practical.

    If target_size is None, the original image is returned unchanged.
    """
    height, width = image.shape[:2]
    if target_size is None:
        return image

    target_height, target_width = target_size
    if height == target_height and width == target_width:
        return image

    return cv2.resize(image, (target_width, target_height), interpolation=cv2.INTER_AREA)


def enhance_contrast(image: np.ndarray) -> np.ndarray:
    """Apply CLAHE-based contrast enhancement to improve visibility."""
    lab_image = cv2.cvtColor(image, cv2.COLOR_BGR2LAB)
    l_channel, a_channel, b_channel = cv2.split(lab_image)
    clahe = cv2.createCLAHE(clipLimit=2.0, tileGridSize=(8, 8))
    enhanced_l_channel = clahe.apply(l_channel)
    enhanced_lab_image = cv2.merge((enhanced_l_channel, a_channel, b_channel))
    return cv2.cvtColor(enhanced_lab_image, cv2.COLOR_LAB2BGR)


def preprocess_for_analysis(
    image: np.ndarray,
    target_size: Tuple[int, int] = (512, 512),
    enhance: bool = False,
) -> np.ndarray:
    """Return a standardized image for quality analysis."""
    resized_image = resize_image(image, target_size)
    if enhance:
        resized_image = enhance_contrast(resized_image)
    return resized_image
