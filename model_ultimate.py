# model_ultimate.py - STABLE VERSION for RTX 4060
"""ULTIMATE VICTIM MODEL - NO NAN, STABLE TRAINING"""

import torch
import torch.nn as nn
import torch.nn.functional as F
from transformers import (
    AutoModelForCausalLM,
    AutoTokenizer
)
from peft import LoraConfig, get_peft_model, TaskType
from pathlib import Path
import json
import random

class UltimateVictimModel:
    """Stable victim model - NO NaN loss, optimized for RTX 4060"""
    
    def __init__(self, model_name="microsoft/DialoGPT-small"):
        self.device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
        
        print(f"\n[INFO] Loading model: {model_name}")
        print(f"[INFO] Device: {self.device}")
        
        # Load tokenizer
        self.tokenizer = AutoTokenizer.from_pretrained(model_name)
        self.tokenizer.pad_token = self.tokenizer.eos_token
        self.tokenizer.padding_side = "left"
        
        # Load model - FP32 for stability
        self.model = AutoModelForCausalLM.from_pretrained(
            model_name,
            torch_dtype=torch.float32,
            device_map=None
        ).to(self.device)
        
        # Apply LoRA with conservative settings
        self._apply_lora()
        
        # Response database
        self.victim_responses = self._build_responses()
        
        # Count parameters
        self.trainable_params = sum(p.numel() for p in self.model.parameters() if p.requires_grad)
        self.total_params = self.model.num_parameters()
        
        print(f"\n[INFO] Model Ready:")
        print(f"   Total parameters: {self.total_params:,}")
        print(f"   Trainable parameters: {self.trainable_params:,}")
        print(f"   Device: {self.device}")
    
    def _apply_lora(self):
        """Apply LoRA with DialoGPT-specific modules"""
        print(f"\n[INFO] Applying LoRA...")
        
        lora_config = LoraConfig(
            task_type=TaskType.CAUSAL_LM,
            r=4,
            lora_alpha=8,
            lora_dropout=0.1,
            target_modules=["c_attn", "c_proj"],
            bias="none",
        )
        
        self.model = get_peft_model(self.model, lora_config)
        print(f"[INFO] LoRA applied - Trainable parameters: {self.trainable_params:,}")
    
    def _build_responses(self):
        """Response database - Victim only"""
        return {
            'skeptical': [
                "How can I verify this is legitimate?",
                "This sounds too good to be true.",
                "I need to verify this first.",
                "This seems suspicious to me.",
                "Can you provide documentation?",
                "How do I know you're legitimate?",
                "I'm not convinced this is real.",
                "What proof can you offer?",
                "I need to verify your credentials.",
                "This raises several red flags."
            ],
            'dismissive': [
                "I'm not interested, thank you.",
                "Please stop contacting me.",
                "No thank you.",
                "I don't send money to strangers.",
                "This is clearly a scam.",
                "Please remove me from your list.",
                "I don't participate in these offers.",
                "Do not contact me again.",
                "This conversation is over.",
                "I'm blocking you now."
            ],
            'cautious': [
                "I need to think about this.",
                "I'll need some time.",
                "I'm not comfortable with this.",
                "I need to discuss it with family.",
                "Let me do some research first.",
                "I'll get back to you later.",
                "This is a big decision.",
                "I need more information first.",
                "I should verify this first.",
                "Give me some time to consider."
            ],
            'tech_savvy': [
                "I have my own antivirus software.",
                "I never click links in unsolicited messages.",
                "Microsoft doesn't cold call customers.",
                "This is a known tech support scam.",
                "No legitimate company asks for gift cards.",
                "I'll contact support through the official website.",
                "I don't grant remote access to strangers.",
                "My computer has built-in protection.",
                "I can fix computer issues myself.",
                "Your number matches reported scam numbers."
            ],
            'romance_aware': [
                "We've never met in person.",
                "I don't send money to people I've never met.",
                "This is moving too fast.",
                "This feels like a romance scam.",
                "I'm not comfortable with this situation.",
                "If you cared, you wouldn't ask for money.",
                "This is a classic romance scam script.",
                "Why do you need money from a stranger?",
                "Let's meet in person first.",
                "I've seen this exact message on scam warning sites."
            ],
            'verification': [
                "What's your company name?",
                "Do you have a website?",
                "What's your physical address?",
                "Can you provide references?",
                "What's your registration number?",
                "Who regulates your business?",
                "How long have you been operating?",
                "Can I speak to your manager?",
                "What's your Better Business Bureau rating?",
                "Do you have any certifications?"
            ]
        }
    
    def generate_response(self, scammer_message, temperature=0.7):
        """Generate victim response - NO ECHOING"""
        try:
            inputs = self.tokenizer.encode(
                scammer_message, 
                return_tensors="pt",
                truncation=True,
                max_length=256
            ).to(self.device)
            
            attention_mask = torch.ones_like(inputs).to(self.device)
            
            with torch.no_grad():
                outputs = self.model.generate(
                    inputs,
                    attention_mask=attention_mask,
                    max_new_tokens=30,
                    do_sample=True,
                    temperature=temperature,
                    top_p=0.9,
                    repetition_penalty=1.1,
                    pad_token_id=self.tokenizer.eos_token_id,
                    eos_token_id=self.tokenizer.eos_token_id
                )
            
            response = self.tokenizer.decode(outputs[0][inputs.shape[1]:], skip_special_tokens=True)
            response = response.strip()
            
            # Validate response
            if response and len(response) > 5:
                # Check for echoing
                if scammer_message[:20].lower() not in response.lower():
                    return response
                
        except Exception as e:
            print(f"[WARNING] Generation failed: {e}")
        
        # Fallback
        return random.choice(self.victim_responses['skeptical'])
    
    def train_step(self, scammer_text, victim_text, optimizer):
        """Single training step - STABLE, NO NAN"""
        self.model.train()
        
        # Truncate for memory
        scammer_text = scammer_text[:200]
        victim_text = victim_text[:100]
        
        full_text = f"{scammer_text} {victim_text}"
        
        inputs = self.tokenizer(
            full_text,
            return_tensors="pt",
            truncation=True,
            max_length=256,
            padding=True
        ).to(self.device)
        
        labels = inputs['input_ids'].clone()
        scammer_len = len(self.tokenizer(scammer_text)['input_ids'])
        labels[0, :scammer_len] = -100
        
        # Forward pass
        outputs = self.model(**inputs, labels=labels)
        loss = outputs.loss
        
        # Check for NaN
        if torch.isnan(loss):
            print("[WARNING] NaN loss detected, skipping step")
            return 0.0
        
        # Backward pass
        optimizer.zero_grad()
        loss.backward()
        
        # Gradient clipping - CRITICAL for stability
        torch.nn.utils.clip_grad_norm_(self.model.parameters(), 0.5)
        
        optimizer.step()
        
        return loss.item()
    
    def save(self, path):
        """Save model"""
        save_path = Path(path)
        save_path.mkdir(parents=True, exist_ok=True)
        
        self.model.save_pretrained(save_path)
        self.tokenizer.save_pretrained(save_path)
        
        metadata = {
            'model_type': 'UltimateVictimModel',
            'base_model': 'DialoGPT-small',
            'parameters': self.total_params,
            'trainable_parameters': self.trainable_params
        }
        
        with open(save_path / 'metadata.json', 'w') as f:
            json.dump(metadata, f, indent=2)
        
        print(f"[INFO] Model saved to {save_path}")
    
    @classmethod
    def load(cls, path):
        """Load saved model"""
        instance = cls(model_name=path)
        return instance