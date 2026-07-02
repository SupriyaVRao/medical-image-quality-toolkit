# Medical Imaging AI Toolkit

[![Python](https://img.shields.io/badge/Python-3.10%2B-blue.svg)](https://www.python.org/)
[![OpenCV](https://img.shields.io/badge/OpenCV-4.x-green.svg)](https://opencv.org/)
[![NumPy](https://img.shields.io/badge/NumPy-2.x-orange.svg)](https://numpy.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

Medical Imaging AI Toolkit provides a modular validation layer for healthcare AI engineering teams. It evaluates image quality before inference, surfaces potential preprocessing needs, and produces structured output for integration with validation or deployment workflows.

## Problem Statement

Medical image quality directly impacts AI performance. Images with blur, poor contrast, low brightness, or insufficient sharpness can reduce model accuracy and lead to unreliable predictions. This toolkit provides an early validation step to identify image issues before they enter an inference workflow.

## Why Image Quality Matters Before AI Inference

Reliable healthcare AI depends on high-quality input data. Assessing image quality before inference can:

- reduce false positives and false negatives
- prevent downstream model degradation
- enable early preprocessing decisions
- improve clinical trust and reproducibility

## Features

- Image loading for PNG, JPG, and JPEG formats
- Image quality assessment
- Blur detection
- Brightness analysis
- Contrast analysis
- Sharpness estimation
- AI readiness scoring
- Histogram generation
- Before vs after visualization
- Logging
- JSON report generation

## Key Highlights

- Modular Architecture
- Healthcare-focused Image Quality Assessment
- AI Readiness Scoring
- Logging
- JSON Report Generation
- Command Line Interface
- Multi-Modality Support

## Supported Modalities

- Chest X-ray
- Brain CT
- Fetal Ultrasound

## Project Architecture

The toolkit is implemented in modular Python packages:

- `src/image_loader` — image loading and validation
- `src/preprocessing` — resizing and contrast enhancement
- `src/quality_analyzer` — metric computation and readiness scoring
- `src/visualization` — comparison and histogram charts
- `src/utils` — logging and JSON-safe serialization

### Folder Structure

```text
Medical-Imaging-AI-Toolkit/
├── LICENSE
├── README.md
├── requirements.txt
├── main.py
├── sample_data/
├── src/
│   ├── analysis/
│   │   └── pipeline.py
│   ├── image_loader/
│   │   └── loader.py
│   ├── preprocessing/
│   │   └── preprocess.py
│   ├── quality_analyzer/
│   │   └── quality_metrics.py
│   ├── utils/
│   │   ├── logger.py
│   │   └── serialization.py
│   └── visualization/
│       └── visualize.py
```

## Installation

Install the runtime dependencies:

```bash
pip install -r requirements.txt
```

## Usage

Analyze a single image:

```bash
python main.py sample_data/chest_xray.jpg
```

Write the detailed report to JSON:

```bash
python main.py sample_data/chest_xray.jpg --output-json report.json
```

## Example Commands

```bash
python main.py sample_data/chest_xray.jpg
python main.py sample_data/brain_ct.jpg --output-json analysis_report.json
```

## Example Output

The toolkit produces a structured terminal report, a before/after comparison image, and a histogram visualization.

```text
==================================================
Medical Imaging AI Toolkit
Medical Image Quality Report
==================================================

Image Information
-----------------
Image Name: chest_xray.jpg
Image Resolution: 447x447

Quality Metrics
---------------
Blur Score: 71.42
Brightness: 113.55
Contrast: 66.34
Sharpness: 5.49

AI Readiness
------------
Overall Score: 51.69
Readiness Level: Fair

Recommendations
---------------
⚠ Image may need preprocessing before AI inference.
✓ Blur level is acceptable.
✓ Brightness is within a healthy range.
✓ Contrast is acceptable.
✓ Sharpness is acceptable.

Output Information
------------------
Comparison image location: analysis_output/chest_xray_comparison.png
Histogram image location: analysis_output/chest_xray_histogram.png
```

## AI Readiness Score

The AI Readiness Score is a heuristic summary of image quality generated from the toolkit’s individual metrics. It combines:

- blur measurement based on Laplacian variance
- brightness evaluation from grayscale mean intensity
- contrast estimation from grayscale standard deviation
- sharpness approximation from Laplacian magnitude

The score is expressed as a percentage and categorized into readiness levels such as Excellent, Good, Fair, or Poor.

## Workflow

Input Medical Image
↓
Quality Assessment
↓
Image Enhancement
↓
AI Readiness Score
↓
Visualization & Report

## Project Screenshots

### Chest X-ray Analysis

![Chest X-ray](assets/screenshots/chest_xray_result.png)

### Brain CT Analysis

![Brain CT](assets/screenshots/brain_ct_result.png)

### Fetal Ultrasound Analysis

![Fetal Ultrasound](assets/screenshots/fetal_ultrasound_result.png)

### Terminal Output

![Terminal](assets/screenshots/terminal_output.png)

## Technologies Used

- Python
- OpenCV
- NumPy
- Matplotlib

## Future Improvements

- Native DICOM Support
- Batch Image Processing
- PDF Report Generation
- Docker Deployment
- REST API
- Interactive Dashboard

## Contribution Guidelines

Contributions are welcome via pull requests. Please keep changes focused, maintain the existing architecture, and verify that new code preserves the current command-line experience.

## License

This project is licensed under the MIT License.
