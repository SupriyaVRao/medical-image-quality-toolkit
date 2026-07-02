"""Command-line entry point for the Medical Imaging AI Toolkit."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Any

from src.analysis import MedicalImageAnalyzer
from src.utils import to_json_serializable


def _build_recommendations(analysis: dict[str, Any]) -> list[str]:
    """Create human-friendly recommendations from the computed metrics."""
    readiness = analysis["ai_readiness"]
    score = float(readiness["ai_readiness_score"])
    blur = float(analysis["blur"])
    brightness = float(analysis["brightness"])
    contrast = float(analysis["contrast"])
    sharpness = float(analysis["sharpness"])

    recommendations: list[str] = []

    if score >= 80:
        recommendations.append("✓ Image suitable for AI inference.")
    else:
        recommendations.append("⚠ Image may need preprocessing before AI inference.")

    if blur <= 100:
        recommendations.append("✓ Blur level is acceptable.")
    else:
        recommendations.append("⚠ Blur is high; consider denoising or reacquisition.")

    if 85 <= brightness <= 170:
        recommendations.append("✓ Brightness is within a healthy range.")
    elif brightness < 85:
        recommendations.append("⚠ Brightness is slightly low; consider normalization.")
    else:
        recommendations.append("⚠ Brightness is high; consider normalization.")

    if contrast >= 40:
        recommendations.append("✓ Contrast is acceptable.")
    else:
        recommendations.append("⚠ Contrast is low; consider enhancement.")

    if sharpness >= 5:
        recommendations.append("✓ Sharpness is acceptable.")
    else:
        recommendations.append("⚠ Sharpness is low; consider sharpening.")

    return recommendations[:5]


def _relative_path(path_value: str, root: Path) -> str:
    """Return a normalized relative path if the value is under the repository root."""
    try:
        return Path(path_value).relative_to(root).as_posix()
    except (ValueError, TypeError):
        return Path(path_value).as_posix()


def _format_report(result: dict[str, Any], log_file_path: str | None, repo_root: Path) -> str:
    """Format a professional terminal report for the user."""
    analysis = result["analysis"]
    readiness = analysis["ai_readiness"]
    image_resolution = result["image_resolution"]

    comparison_path = _relative_path(result["plot_path"], repo_root)
    histogram_path = _relative_path(result["histogram_path"], repo_root)

    lines = [
        "=" * 50,
        "Medical Imaging AI Toolkit",
        "Medical Image Quality Report",
        "=" * 50,
        "",
        "Image Information",
        "-----------------",
        f"Image Name: {result['image_name']}",
        f"Image Resolution: {image_resolution['width']}x{image_resolution['height']}",
        "",
        "Quality Metrics",
        "---------------",
        f"Blur Score: {analysis['blur']:.2f}",
        f"Brightness: {analysis['brightness']:.2f}",
        f"Contrast: {analysis['contrast']:.2f}",
        f"Sharpness: {analysis['sharpness']:.2f}",
        "",
        "AI Readiness",
        "------------",
        f"Overall Score: {readiness['ai_readiness_score']:.2f}",
        f"Readiness Level: {readiness['readiness_level']}",
        "",
        "Recommendations",
        "---------------",
    ]

    lines.extend(_build_recommendations(analysis))
    lines.extend(
        [
            "",
            "Output Information",
            "------------------",
            f"Comparison image location: {comparison_path}",
            f"Histogram image location: {histogram_path}",
            f"Log file location: {log_file_path or 'No log file configured'}",
        ]
    )
    return "\n".join(lines)


def main() -> None:
    parser = argparse.ArgumentParser(description="Analyze medical images before AI inference")
    parser.add_argument("image_path", help="Path to a PNG, JPG, or JPEG image")
    parser.add_argument("--log-file", default=None, help="Optional path for a log file")
    parser.add_argument("--output-json", default=None, help="Optional path to write the analysis report as JSON")
    args = parser.parse_args()

    repo_root = Path(__file__).resolve().parent
    try:
        analyzer = MedicalImageAnalyzer(log_file=args.log_file)
        result = analyzer.analyze(args.image_path)
        serializable_result = to_json_serializable(result)

        print(_format_report(serializable_result, args.log_file, repo_root))

        if args.output_json:
            output_path = Path(args.output_json)
            output_path.parent.mkdir(parents=True, exist_ok=True)
            output_path.write_text(json.dumps(serializable_result, indent=2), encoding="utf-8")
    except FileNotFoundError as err:
        print(f"Error: {err}", file=sys.stderr)
        raise SystemExit(1)
    except ValueError as err:
        print(f"Error: {err}", file=sys.stderr)
        raise SystemExit(1)
    except OSError as err:
        print(f"File system error: {err}", file=sys.stderr)
        raise SystemExit(1)
    except Exception as err:
        print(f"Unexpected error: {err}", file=sys.stderr)
        raise SystemExit(1)


if __name__ == "__main__":
    main()
