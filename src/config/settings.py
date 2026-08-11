"""
Project Configuration
"""

from pathlib import Path


# Project Root
PROJECT_ROOT = Path(__file__).resolve().parents[2]

# Output Folders
REPORTS_PATH = PROJECT_ROOT / "reports"
IMAGES_PATH = PROJECT_ROOT / "images"

# Create folders automatically if they don't exist
REPORTS_PATH.mkdir(exist_ok=True)
IMAGES_PATH.mkdir(exist_ok=True)

# Machine Learning
RANDOM_STATE = 42

# Forecasting
FORECAST_MONTHS = 12