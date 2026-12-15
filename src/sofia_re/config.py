"""Configuration file for the Sofia real estate data project."""
from pathlib import Path

# Paths
PROJECT_ROOT = Path(__file__).resolve().parents[2]
DATA_DIR = PROJECT_ROOT / "data"
RAW_DATA_DIR = DATA_DIR / "raw"
PROCESSED_DATA_DIR = DATA_DIR / "processed"
EXTERNAL_DATA_DIR = DATA_DIR / "external"
FIGURES_DIR = PROJECT_ROOT / "reports" / "figures"

# API Configuration
BASE_URL = "https://opendata.imotesa.bg"
CITY = "sofiya"
PROPERTY_TYPE = "apartment"
DEALS = ("sale", "rent")
ROOMS = tuple(range(1, 6))
