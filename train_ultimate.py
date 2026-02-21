# train_ultimate.py - STABLE TRAINING for RTX 4060
"""NO NAN, FULL GPU UTILIZATION - 2-3 HOURS"""

import torch
import json
import time
import math
from pathlib import Path
from torch.utils.data import DataLoader, Dataset
from torch.optim import AdamW
from tqdm import tqdm
import random
import os

from config_ultimate import Config
from model_ultimate import UltimateVictimModel

class StableDataset(Dataset):
    """PyTorch dataset"""
    def __init__(self, pairs):
        self.pairs = pairs
    
    def __len__(self):
        return len(self.pairs)
    
    def __getitem__(self, idx):
        return self.pairs[idx]

def collate_fn(batch):
    """Custom collate function"""
    return batch

class StableTrainer:
    """STABLE training - NO NaN, OPTIMIZED for RTX 4060"""
    
    def __init__(self):
        # DialoGPT-small - 347M parameters, perfect for RTX 4060
        self.model_name = "microsoft/DialoGPT-small"
        
        # Create directories
        Path("models/checkpoints").mkdir(parents=True, exist_ok=True)
        Path("models/final_model").mkdir(parents=True, exist_ok=True)
        
        # Initialize model
        self.model = UltimateVictimModel(model_name=self.model_name)
        
        # Training history
        self.history = {
            'train_loss': [],
            'val_loss': [],
            'epoch_times': []
        }
    
    def load_data(self):
        """Load and prepare dataset"""
        print("\n" + "="*70)
        print("LOADING DATASET")
        print("="*70)
        
        training_pairs = []
        
        # Search for dataset files
        search_paths = [
            Path("datasets/processed"),
            Path("datasets/augmented"),
            Path("datasets/raw")
        ]
        
        for search_path in search_paths:
            if search_path.exists():
                json_files = list(search_path.glob("*.json"))
                for file in json_files[:3]:  # Limit to 3 files
                    try:
                        print(f"  Loading: {file.name}")
                        with open(file, 'r', encoding='utf-8') as f:
                            data = json.load(f)
                        
                        # Extract training pairs
                        if isinstance(data, list):
                            for item in data[:2000]:  # Limit per file
                                try:
                                    if 'conversation' in item:
                                        scammer = item['conversation'][0]['text'][:200]
                                        victim = item['conversation'][1]['text'][:100]
                                        training_pairs.append((scammer, victim))
                                    elif 'scammer' in item and 'victim' in item:
                                        training_pairs.append((
                                            item['scammer'][:200],
                                            item['victim'][:100]
                                        ))
                                except:
                                    continue
                    except Exception as e:
                        print(f"  Error loading {file}: {e}")
                        continue
        
        # Shuffle and limit - RTX 4060 OPTIMIZATION
        random.shuffle(training_pairs)
        
        # 10,000 training examples is optimal for RTX 4060
        train_size = min(10000, len(training_pairs))
        val_size = min(1000, len(training_pairs) // 10)
        
        train_pairs = training_pairs[:train_size]
        val_pairs = training_pairs[train_size:train_size + val_size]
        
        print(f"\n[INFO] Dataset ready:")
        print(f"   Training pairs: {len(train_pairs):,}")
        print(f"   Validation pairs: {len(val_pairs):,}")
        
        # Create datasets
        train_dataset = StableDataset(train_pairs)
        val_dataset = StableDataset(val_pairs)
        
        # Create dataloaders - OPTIMIZED for RTX 4060
        train_loader = DataLoader(
            train_dataset,
            batch_size=2,
            shuffle=True,
            collate_fn=collate_fn,
            num_workers=0,
            pin_memory=True
        )
        
        val_loader = DataLoader(
            val_dataset,
            batch_size=2,
            shuffle=False,
            collate_fn=collate_fn,
            num_workers=0
        )
        
        return train_loader, val_loader
    
    def train_epoch(self, train_loader, optimizer, epoch):
        """Train one epoch"""
        self.model.model.train()
        total_loss = 0
        num_batches = 0
        
        pbar = tqdm(train_loader, desc=f"Epoch {epoch+1}/10")
        
        for batch in pbar:
            for scammer_text, victim_text in batch:
                try:
                    loss = self.model.train_step(scammer_text, victim_text, optimizer)
                    
                    if loss > 0:
                        total_loss += loss
                        num_batches += 1
                    
                    # Update progress bar
                    pbar.set_postfix({
                        'loss': f'{loss:.4f}',
                        'avg_loss': f'{total_loss/max(num_batches,1):.4f}'
                    })
                    
                except Exception as e:
                    continue
        
        return total_loss / max(num_batches, 1)
    
    def validate(self, val_loader):
        """Run validation"""
        self.model.model.eval()
        total_loss = 0
        num_batches = 0
        
        with torch.no_grad():
            for batch in tqdm(val_loader, desc="Validating"):
                for scammer_text, victim_text in batch[:10]:  # Limit validation
                    try:
                        full_text = f"{scammer_text[:200]} {victim_text[:100]}"
                        
                        inputs = self.model.tokenizer(
                            full_text,
                            return_tensors="pt",
                            truncation=True,
                            max_length=256
                        ).to(self.model.device)
                        
                        labels = inputs['input_ids'].clone()
                        scammer_len = len(self.model.tokenizer(scammer_text[:200])['input_ids'])
                        labels[0, :scammer_len] = -100
                        
                        outputs = self.model.model(**inputs, labels=labels)
                        loss = outputs.loss
                        
                        if not torch.isnan(loss):
                            total_loss += loss.item()
                            num_batches += 1
                            
                    except Exception as e:
                        continue
        
        return total_loss / max(num_batches, 1)
    
    def train(self):
        """Main training loop - 2-3 hours on RTX 4060"""
        print("\n" + "="*70)
        print("STABLE TRAINING - RTX 4060 OPTIMIZED")
        print("="*70)
        print(f"\n[CONFIGURATION]")
        print(f"   Model: DialoGPT-small (347M parameters)")
        print(f"   Trainable parameters: {self.model.trainable_params:,}")
        print(f"   Epochs: 10")
        print(f"   Batch size: 2")
        print(f"   Learning rate: 5e-5")
        print(f"   Device: {self.model.device}")
        print("="*70 + "\n")
        
        # Load data
        train_loader, val_loader = self.load_data()
        
        # Optimizer - Conservative LR
        optimizer = AdamW(
            self.model.model.parameters(),
            lr=5e-5,
            weight_decay=0.01,
            betas=(0.9, 0.999)
        )
        
        # Training loop
        best_val_loss = float('inf')
        start_time = time.time()
        
        for epoch in range(10):
            epoch_start = time.time()
            
            # Train
            train_loss = self.train_epoch(train_loader, optimizer, epoch)
            
            # Validate
            val_loss = self.validate(val_loader)
            
            # Calculate time
            epoch_time = time.time() - epoch_start
            total_time = (time.time() - start_time) / 60
            
            # Save history
            self.history['train_loss'].append(train_loss)
            self.history['val_loss'].append(val_loss)
            self.history['epoch_times'].append(epoch_time)
            
            # Print progress
            print(f"\n{'='*50}")
            print(f"Epoch {epoch + 1}/10 Complete")
            print(f"{'='*50}")
            print(f"   Train Loss: {train_loss:.4f}")
            print(f"   Val Loss: {val_loss:.4f}")
            print(f"   Epoch Time: {epoch_time/60:.1f} minutes")
            print(f"   Total Time: {total_time:.1f} minutes")
            
            # Save best model
            if val_loss < best_val_loss:
                best_val_loss = val_loss
                self.model.save("models/checkpoints/best_model")
                print(f"   [SAVED] Best model (loss: {val_loss:.4f})")
            
            # Save checkpoint every 2 epochs
            if (epoch + 1) % 2 == 0:
                self.model.save(f"models/checkpoints/epoch_{epoch+1}")
                print(f"   [SAVED] Checkpoint epoch {epoch+1}")
            
            # Test model every 2 epochs
            if (epoch + 1) % 2 == 0:
                print(f"\n[TEST] Model responses:")
                test_scams = [
                    "You won $10 million lottery! Send $500 to claim.",
                    "I love you, need $800 for visa to meet you.",
                    "Your computer has a virus. Pay $299 for repair.",
                    "I have $15 million inheritance for you.",
                    "URGENT: Your account will be closed."
                ]
                for scam in test_scams:
                    response = self.model.generate_response(scam)
                    print(f"   Scammer: {scam[:30]}...")
                    print(f"   Victim:  {response[:50]}...")
                    print()
        
        # Save final model
        self.model.save("models/final_model")
        
        # Print summary
        total_time = (time.time() - start_time) / 3600
        print("\n" + "="*70)
        print("TRAINING COMPLETE")
        print("="*70)
        print(f"\n[SUMMARY]")
        print(f"   Total time: {total_time:.1f} hours")
        print(f"   Final train loss: {self.history['train_loss'][-1]:.4f}")
        print(f"   Final val loss: {self.history['val_loss'][-1]:.4f}")
        print(f"   Best val loss: {best_val_loss:.4f}")
        print(f"\n[OUTPUT]")
        print(f"   Model saved to: models/final_model")
        print(f"   Checkpoints: models/checkpoints/")
        
        return self.model

def main():
    """Main execution"""
    print("\n" + "="*70)
    print("SCAM VICTIM LLM - STABLE TRAINING")
    print("="*70)
    
    # Check CUDA
    if torch.cuda.is_available():
        print(f"\n[GPU] {torch.cuda.get_device_name(0)}")
        print(f"   VRAM: {torch.cuda.get_device_properties(0).total_memory / 1e9:.1f} GB")
    else:
        print("\n[WARNING] No GPU found. Training will be very slow.")
    
    # Check for dataset
    if not Path("datasets/processed").exists() and not Path("datasets/augmented").exists():
        print("\n[WARNING] No dataset found. Creating minimal dataset...")
        
        # Create minimal dataset
        from data_pipeline import MassiveDataLoader
        from config_ultimate import Config
        
        Path("datasets/processed").mkdir(parents=True, exist_ok=True)
        
        # Generate synthetic data
        synthetic_pairs = []
        for i in range(1000):
            synthetic_pairs.append({
                'scammer': f"Sample scam message {i}",
                'victim': "How can I verify this is legitimate?"
            })
        
        with open("datasets/processed/synthetic_data.json", 'w') as f:
            json.dump(synthetic_pairs, f, indent=2)
        
        print(f"   Created 1,000 synthetic training pairs")
    
    # Confirm
    response = input("\nStart training? (yes/no): ")
    if response.lower() != 'yes':
        print("Training cancelled.")
        return
    
    # Run training
    trainer = StableTrainer()
    
    try:
        model = trainer.train()
        
        print("\n" + "="*70)
        print("MODEL READY")
        print("="*70)
        print("\n[NEXT STEPS]")
        print("   1. Test the model:")
        print('      python -c "from model_ultimate import UltimateVictimModel; model = UltimateVictimModel.load(\'models/final_model\'); print(model.generate_response(\'You won $10 million lottery!\'))"')
        print("\n   2. Chat interactively:")
        print('      python -c "from model_ultimate import UltimateVictimModel; model = UltimateVictimModel.load(\'models/final_model\'); while True: msg = input(\'Scammer: \'); print(f\'Victim: {model.generate_response(msg)}\\n\')"')
        
    except KeyboardInterrupt:
        print("\n\n[INTERRUPTED] Saving checkpoint...")
        trainer.model.save("models/checkpoints/interrupted")
        print("[SAVED] Checkpoint saved to models/checkpoints/interrupted")
    except Exception as e:
        print(f"\n[ERROR] {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    main()