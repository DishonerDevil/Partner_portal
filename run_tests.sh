#!/bin/bash

# Activate virtual environment
source venv/bin/activate

# Set Python path to include project root
export PYTHONPATH="${PYTHONPATH}:$(pwd)"

# Install Playwright browsers if not already installed
playwright install

# Run pytest tests
pytest src/test/ -v

# Deactivate virtual environment
deactivate 