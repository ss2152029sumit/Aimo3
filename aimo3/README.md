# AIMO3 Project

This project implements a phased approach to solving the AI Math Olympiad 3 (AIMO3) competition on Kaggle. The architecture is designed for iterative development, from baseline models to advanced fine-tuning and final submission.

## Project Structure

- **phase0_setup/**: Environment validation and initial testing.
- **phase1_baseline/**: Basic model pipeline with prompt engineering and ensemble voting.
- **phase2_adaptive/**: Adaptive inference based on problem difficulty and time management.
- **phase3_finetune/**: Fine-tuning a GPT model on custom datasets.
- **phase4_genselect/**: Generation selection for improved output quality.
- **phase5_final/**: Full pipeline integration for Kaggle submission.
- **utils/**: Shared utilities like logging and formatting.
- **tests/**: Unit tests and reference data.
- **data/**: Competition data and training sets.

## Setup

1. Install dependencies: `pip install -r requirements.txt`
2. For fine-tuning: `pip install -r requirements_finetune.txt`
3. Run setup script: `./setup.sh`
4. Configure environment variables in `.env`

## Usage

Follow the phases sequentially. Start with `phase0_setup/validate_env.py` to ensure your environment is ready.

## Submission

The final submission is `phase5_final/kaggle_final_submission.ipynb`.