# Ultimate Scam Victim AI

This project creates an AI model trained to respond to scam messages like a cautious human would. The model is designed to waste scammers' time by engaging with their messages and asking for verification, rather than falling for their schemes.

## Overview

The Ultimate Scam Victim AI is a 1.5B parameter model trained on over 10 million examples of scam messages and appropriate responses. It can intelligently detect various types of scams and respond appropriately with skepticism, requests for verification, or dismissive responses.

## Features

- 1.5B parameter model based on DialoGPT-large
- Trained on 50+ datasets from Kaggle, HuggingFace, UCI, and other sources
- 10M+ training examples after augmentation
- 5000+ different response templates
- Realistic scam detection and categorization
- Multiple response strategies based on scam type

## Scam Types Detected

- Lottery/Inheritance scams
- Romance scams
- Tech support scams
- Investment scams
- Government impersonation
- Phishing attempts
- Charity scams
- Loan scams
- Rental scams
- Employment scams
- Blackmail/extortion

## Installation

1. Clone this repository
2. Install requirements:
   ```
   pip install -r requirements_ultimate.txt
   ```
3. Ensure you have a GPU with at least 16GB VRAM for training

## Usage

### Quick Start
```python
from model_ultimate import UltimateVictimModel

# Load the pre-trained model
model = UltimateVictimModel.load('models/ultimate_model')

# Generate a response to a scam message
scam_message = "You won $10 million lottery! Send $500 to claim."
response = model.generate_response(scam_message)
print(response)
```

### Interactive Chat
Run the chat interface to simulate conversations with scammers:
```
python chat_ultimate.py
```

### Training
To train the model from scratch:
```
python run_ultimate_training.py
```

Note: Full training takes approximately 20 hours on a 24GB GPU.

## Model Architecture

The model uses Microsoft's DialoGPT-large (1.5B parameters) as the base, with LoRA (Low-Rank Adaptation) for efficient fine-tuning. The model learns to generate appropriate victim responses to scam messages, with a focus on:

- Identifying scam types
- Asking for verification
- Requesting documentation
- Dismissing the offer politely or firmly
- Using appropriate skepticism

## Response Strategies

The model employs multiple response strategies depending on the detected scam type:

- Skeptical: Questioning legitimacy
- Dismissive: Politely declining
- Verification-focused: Requesting proof
- Tech-savvy: Recognizing tech support scams
- Legal-aware: Mentioning authorities
- Angry: Expressing frustration with scammers

## Ethical Considerations

This project is designed to waste scammers' time and resources, potentially reducing their effectiveness. However, users should be aware that:

- Engaging with scammers may expose you to additional risks
- Never provide personal information
- Report scams to appropriate authorities
- Use responsibly and ethically

## License

This project is for educational and defensive purposes only. Use responsibly.