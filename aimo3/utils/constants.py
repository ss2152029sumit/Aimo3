"""
Constants used across the AIMO3 project.
"""

# Model configurations
DEFAULT_MODEL = "gpt-3.5-turbo"
FINETUNE_MODEL = "gpt2"

# Time limits (in seconds)
MAX_TIME_PER_PROBLEM = 300
TOTAL_TIME_LIMIT = 3600

# Voting configurations
NUM_VOTES = 5

# File paths
DATA_DIR = "data/"
REFERENCE_CSV = DATA_DIR + "reference.csv"
TRAIN_JSONL = DATA_DIR + "aimo3_train.jsonl"
SAMPLE_SUBMISSION = DATA_DIR + "sample_submission.csv"

# API settings
MAX_TOKENS = 2048
TEMPERATURE = 0.7