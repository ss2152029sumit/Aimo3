#!/usr/bin/env python3
"""
Test loading a transformer model.
"""

from transformers import AutoTokenizer, AutoModelForCausalLM
import torch

MODEL_NAME = "gpt2"  # Small model for testing

def test_model_load():
    try:
        print("Loading tokenizer...")
        tokenizer = AutoTokenizer.from_pretrained(MODEL_NAME)
        print("✓ Tokenizer loaded")

        print("Loading model...")
        model = AutoModelForCausalLM.from_pretrained(MODEL_NAME)
        print("✓ Model loaded")

        # Test inference
        inputs = tokenizer("Hello, world!", return_tensors="pt")
        with torch.no_grad():
            outputs = model(**inputs)
        print("✓ Model inference successful")

        return True
    except Exception as e:
        print(f"✗ Model load failed: {e}")
        return False

if __name__ == "__main__":
    test_model_load()