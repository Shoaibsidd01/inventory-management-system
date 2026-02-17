"""
Configuration settings for the Inventory Management System
"""

import os
from pathlib import Path

# Base directory
BASE_DIR = Path(__file__).resolve().parent.parent

# Data directory
DATA_DIR = BASE_DIR / "data"

# JSON file paths
PRODUCTS_FILE = DATA_DIR / "products.json"
INVENTORY_FILE = DATA_DIR / "inventory.json"
TRANSACTIONS_FILE = DATA_DIR / "transactions.json"
BATCHES_FILE = DATA_DIR / "batches.json"
SUPPLIERS_FILE = DATA_DIR / "suppliers.json"
LOCATIONS_FILE = DATA_DIR / "locations.json"

# Ensure data directory exists
DATA_DIR.mkdir(exist_ok=True)

# Application settings
APP_NAME = "Inventory Management System"
APP_VERSION = "1.0.0"
API_PREFIX = "/api/v1"

# Performance settings
QUERY_TIMEOUT_SECONDS = 2
REPORT_TIMEOUT_SECONDS = 10
MAX_CONCURRENT_USERS = 50

# Audit settings
AUDIT_RETENTION_YEARS = 7

# Expiration settings
EXPIRATION_WARNING_DAYS = 7
