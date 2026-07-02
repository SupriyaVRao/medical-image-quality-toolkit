"""Compute image quality metrics for medical imaging AI readiness."""

from typing import Any, Dict

import cv2
import numpy as np


def _safe_mean(values: np.ndarray) -> float:
    """Return the mean of values, defaulting to 0.0 for empty arrays."""
    return float(np.mean(values)) if values.size else 0.0


def estimate_blur(image: np.ndarray) -> float:
    """Estimate image blur using the variance of Laplacian."""
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    return float(cv2.Laplacian(gray, cv2.CV_64F).var())


def estimate_brightness(image: np.ndarray) -> float:
    """Calculate the mean pixel intensity in grayscale."""
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    return _safe_mean(gray)


def estimate_contrast(image: np.ndarray) -> float:
    """Estimate contrast using standard deviation of grayscale intensities."""
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    return float(gray.std())


def estimate_sharpness(image: np.ndarray) -> float:
    """Estimate sharpness as the absolute Laplacian response magnitude."""
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    laplacian = cv2.Laplacian(gray, cv2.CV_64F)
    return float(np.abs(laplacian).mean())


def generate_histogram(image: np.ndarray) -> Dict[str, list[float]]:
    """Generate color histograms for B, G, and R channels."""
    histograms: Dict[str, list[float]] = {}
    for channel_index, channel_name in enumerate(["blue", "green", "red"]):
        hist = cv2.calcHist([image], [channel_index], None, [256], [0, 256])
        histograms[channel_name] = [float(value) for value in hist.ravel()]
    return histograms


def compute_ai_readiness_score(image: np.ndarray) -> Dict[str, Any]:
    """Generate a simple AI readiness score from image quality heuristics."""
    blur = estimate_blur(image)
    brightness = estimate_brightness(image)
    contrast = estimate_contrast(image)
    sharpness = estimate_sharpness(image)

    blur_score = max(0.0, min(1.0, blur / 200.0))
    brightness_score = 1.0 - min(1.0, abs(brightness - 127.5) / 127.5)
    contrast_score = max(0.0, min(1.0, contrast / 100.0))
    sharpness_score = max(0.0, min(1.0, sharpness / 30.0))

    score = round((0.35 * blur_score + 0.25 * brightness_score + 0.2 * contrast_score + 0.2 * sharpness_score) * 100.0, 2)

    if score >= 80:
        readiness = "Excellent"
    elif score >= 60:
        readiness = "Good"
    elif score >= 40:
        readiness = "Fair"
    else:
        readiness = "Poor"

    return {
        "ai_readiness_score": score,
        "readiness_level": readiness,
        "blur_score": round(blur_score * 100.0, 2),
        "brightness_score": round(brightness_score * 100.0, 2),
        "contrast_score": round(contrast_score * 100.0, 2),
        "sharpness_score": round(sharpness_score * 100.0, 2),
        "blur_estimate": round(blur, 3),
        "brightness_estimate": round(brightness, 2),
        "contrast_estimate": round(contrast, 2),
        "sharpness_estimate": round(sharpness, 2),
    }


def analyze_image_quality(image: np.ndarray) -> Dict[str, Any]:
    """Compute a complete quality analysis report for an image."""
    return {
        "blur": round(estimate_blur(image), 3),
        "brightness": round(estimate_brightness(image), 2),
        "contrast": round(estimate_contrast(image), 2),
        "sharpness": round(estimate_sharpness(image), 2),
        "histogram": generate_histogram(image),
        "ai_readiness": compute_ai_readiness_score(image),
    }
