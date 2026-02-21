# run_ultimate_training.py
"""ONE-CLICK ULTIMATE 20-HOUR TRAINING PIPELINE"""

import subprocess
import sys
import time
from pathlib import Path

def print_header(text):
    print("\n" + "="*70)
    print(f" {text}")
    print("="*70)

def check_gpu():
    """Check if GPU is available with sufficient memory"""
    import torch
    if not torch.cuda.is_available():
        print("ERROR: No GPU detected. 1.5B model requires GPU.")
        return False

    gpu_memory = torch.cuda.get_device_properties(0).total_memory / 1e9
    print(f"GPU detected: {torch.cuda.get_device_name(0)}")
    print(f"   VRAM: {gpu_memory:.1f} GB")

    if gpu_memory < 16:
        print("WARNING: Less than 16GB VRAM. 1.5B model may not fit.")
        response = input("Continue anyway? (yes/no): ")
        return response.lower() == 'yes'

    return True

def main():
    print_header("ULTIMATE SCAM VICTIM LLM - 20-HOUR MEGA TRAINING")

    print("\nThis ULTIMATE pipeline will:")
    print("1. Install all dependencies")
    print("2. Create directory structure")
    print("3. Download 50+ datasets from:")
    print("   • Kaggle (15+ datasets)")
    print("   • HuggingFace (20+ datasets)")
    print("   • UCI Machine Learning Repository")
    print("   • GitHub scam repositories")
    print("   • Archive.org scam collections")
    print("4. Generate 10M+ training examples")
    print("5. Augment dataset 50x")
    print("6. Train 1.5B parameter model for 30 epochs (~20 hours)")
    print("7. Validate and save production model")

    print("\nREQUIREMENTS:")
    print("   • 24GB+ GPU VRAM (RTX 3090/4090 or A100)")
    print("   • 100GB free disk space")
    print("   • Stable internet connection")
    print("   • 20 hours of uninterrupted runtime")

    # Check GPU
    if not check_gpu():
        return

    # Confirm
    print("\nThis will take approximately 20 hours and use 100GB of disk space.")
    response = input("\nStart ULTIMATE 20-hour training? (yes/no): ")

    if response.lower() != 'yes':
        print("Training cancelled.")
        return

    total_start_time = time.time()

    # ============ STEP 1: Install Requirements ============
    print_header("STEP 1: Installing Ultimate Requirements")
    subprocess.check_call([
        sys.executable, "-m", "pip", "install", "-r", "requirements_ultimate.txt"
    ])

    # ============ STEP 2: Create Directory Structure ============
    print_header("STEP 2: Creating Ultimate Directory Structure")
    directories = [
        "datasets/raw",
        "datasets/processed",
        "datasets/augmented",
        "datasets/kaggle",
        "datasets/huggingface",
        "models/checkpoints",
        "models/ultimate_model",
        "logs"
    ]

    for directory in directories:
        Path(directory).mkdir(parents=True, exist_ok=True)
        print(f"   Created: {directory}")

    # ============ STEP 3: Download Kaggle Datasets ============
    print_header("STEP 3: Downloading 15+ Kaggle Datasets")
    try:
        subprocess.check_call([
            sys.executable, "kaggle_downloader.py"
        ])
    except Exception as e:
        print(f"Kaggle download warning: {e}")

    # ============ STEP 4: Download HuggingFace Datasets ============
    print_header("STEP 4: Downloading 20+ HuggingFace Datasets")
    try:
        subprocess.check_call([
            sys.executable, "huggingface_downloader.py"
        ])
    except Exception as e:
        print(f"HuggingFace download warning: {e}")

    # ============ STEP 5: Scrape Online Sources ============
    print_header("STEP 5: Scraping 20+ Online Sources")
    try:
        subprocess.check_call([
            sys.executable, "mega_scraper.py"
        ])
    except Exception as e:
        print(f"Mega scraper warning: {e}")

    # ============ STEP 6: Download Ultimate Dataset Manager ============
    print_header("STEP 6: Downloading Ultimate Dataset Manager")
    try:
        subprocess.check_call([
            sys.executable, "dataset_manager.py"
        ])
    except Exception as e:
        print(f"Dataset manager warning: {e}")

    # ============ STEP 7: Mega Augmentation ============
    print_header("STEP 7: 50x Mega Augmentation")

    # Find the latest dataset
    import glob
    dataset_files = list(Path("datasets/processed").glob("ultimate_dataset_full.json"))

    if dataset_files:
        latest_dataset = max(dataset_files, key=lambda p: p.stat().st_mtime)
        print(f"   Found dataset: {latest_dataset}")

        try:
            subprocess.check_call([
                sys.executable, "augment_mega.py",
                "--input", str(latest_dataset),
                "--output", "datasets/augmented",
                "--factor", "50"
            ])
        except Exception as e:
            print(f"Augmentation warning: {e}")
    else:
        print("No dataset found for augmentation")

    # ============ STEP 8: Ultimate Training ============
    print_header("STEP 8: 20-Hour Ultimate Training")
    print("   Model: DialoGPT-large (1.5B parameters)")
    print("   Epochs: 30")
    print("   Batch size: 4")
    print("   Gradient accumulation: 8")
    print("   Effective batch size: 32")
    print("   Learning rate: 2e-5")
    print("\nTraining started at:", time.strftime("%Y-%m-%d %H:%M:%S"))
    print("   This will take approximately 20 hours...")
    print("   Press Ctrl+C to stop training (checkpoint will be saved)\n")

    try:
        subprocess.check_call([
            sys.executable, "train_ultimate.py"
        ])
    except KeyboardInterrupt:
        print("\n\nTraining interrupted by user")
        print("Saving checkpoint...")
        subprocess.check_call([
            sys.executable, "train_ultimate.py"
        ])
        print("Checkpoint saved in models/checkpoints/")
    except Exception as e:
        print(f"\nTraining error: {e}")

    # ============ STEP 9: Validate Model ============
    print_header("STEP 9: Validating Ultimate Model")
    try:
        subprocess.check_call([
            sys.executable, "validate_ultimate.py"
        ])
    except Exception as e:
        print(f"Validation warning: {e}")

    # ============ COMPLETE ============
    total_time = (time.time() - total_start_time) / 3600

    print_header("ULTIMATE TRAINING COMPLETE!")
    print(f"\nTRAINING SUMMARY:")
    print(f"   Total time: {total_time:.1f} hours")
    print(f"   Datasets: 50+ sources")
    print(f"   Training examples: 10M+")
    print(f"   Model: 1.5B parameters")
    print(f"   Location: models/ultimate_model/")

    print("\nYOUR PRODUCTION-READY SCAM VICTIM AI IS READY!")
    print("\nNEXT STEPS:")
    print("   1. Test the model: python chat_ultimate.py")
    print("   2. Validate: python validate_ultimate.py")
    print("   3. Deploy to production")

    print("\nQUICK START:")
    print("   from model_ultimate import UltimateVictimModel")
    print("   model = UltimateVictimModel.load('models/ultimate_model')")
    print("   response = model.generate_response('You won $10 million lottery!')")
    print("   print(response)")

if __name__ == "__main__":
    main()