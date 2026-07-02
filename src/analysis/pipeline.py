"""End-to-end analysis pipeline for medical image readiness."""

from pathlib import Path
from typing import Any, Dict, Optional

from src.image_loader import load_image
from src.preprocessing import preprocess_for_analysis
from src.quality_analyzer import analyze_image_quality
from src.utils import setup_logger, to_json_serializable
from src.visualization import save_comparison_plot, save_histogram_plot


class MedicalImageAnalyzer:
    """High-level pipeline for analyzing medical image quality."""

    def __init__(self, log_file: Optional[str] = None) -> None:
        self.log_file = log_file
        self.logger = setup_logger("medical_imaging_toolkit", log_file=log_file)

    @staticmethod
    def _get_repository_root() -> Path:
        """Return the repository root path for storing analysis outputs."""
        return Path(__file__).resolve().parents[2]

    def analyze(self, image_path: str | Path) -> Dict[str, Any]:
        """Load, preprocess, analyze, and visualize an image."""
        image, resolved_path = load_image(image_path)
        processed = preprocess_for_analysis(image, enhance=True)
        analysis = analyze_image_quality(processed)

        image_path_obj = Path(resolved_path)
        output_dir = self._get_repository_root() / "analysis_output"
        output_dir.mkdir(parents=True, exist_ok=True)

        plot_path = output_dir / f"{image_path_obj.stem}_comparison.png"
        histogram_path = output_dir / f"{image_path_obj.stem}_histogram.png"
        save_comparison_plot(image, processed, plot_path, title="Medical Image Before/After")
        save_histogram_plot(analysis.get("histogram", {}), histogram_path, title="Color Histogram")

        self.logger.info("Analyzed image %s", image_path_obj.name)
        return to_json_serializable(
            {
                "image_path": str(image_path_obj),
                "image_name": image_path_obj.name,
                "image_resolution": {
                    "width": int(image.shape[1]),
                    "height": int(image.shape[0]),
                },
                "analysis": analysis,
                "plot_path": str(plot_path.resolve()),
                "histogram_path": str(histogram_path.resolve()),
                "log_file": self.log_file,
            }
        )
