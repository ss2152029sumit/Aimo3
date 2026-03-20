#!/bin/bash

# Setup script for AIMO3 project

echo "Setting up AIMO3 project..."

# Install Python dependencies
pip install -r requirements.txt

# Create .env if not exists
if [ ! -f .env ]; then
    echo "Creating .env file. Please add your API keys."
    echo "OPENAI_API_KEY=your_key_here" > .env
fi

echo "Setup complete. Run python phase0_setup/validate_env.py to validate."