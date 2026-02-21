# chat_ultimate.py
"""Ultimate production chat interface"""

from model_ultimate import UltimateVictimModel
from config_ultimate import Config
from pathlib import Path
import random

class UltimateChat:
    """Production chat interface for scam victim model"""

    def __init__(self, model_path=None):
        if model_path is None:
            model_path = Config.MODEL_SAVE_PATH

        if Path(model_path).exists():
            print(f"Loading ultimate model from {model_path}")
            self.model = UltimateVictimModel.load(model_path)
        else:
            print(f"Model not found at {model_path}")
            print("Loading base model for testing...")
            self.model = UltimateVictimModel()

        self.conversation_history = []
        self.stats = {
            'conversations': 0,
            'scams_detected': 0,
            'avg_response_time': 0
        }

    def chat(self):
        """Interactive chat session"""
        print("\n" + "="*70)
        print("ULTIMATE SCAM VICTIM AI - PRODUCTION READY")
        print("="*70)
        print("\nYou are the SCAMMER. The AI is a highly-trained VICTIM.")
        print("Type your scam messages below. Commands:")
        print("  /quit    - Exit chat")
        print("  /stats   - Show statistics")
        print("  /test    - Run test cases")
        print("  /clear   - Clear conversation")
        print("  /save    - Save conversation")
        print("="*70 + "\n")

        import time

        while True:
            # Get scammer input
            scammer_msg = input("Scammer: ").strip()

            # Check commands
            if scammer_msg.lower() == '/quit':
                break
            elif scammer_msg.lower() == '/stats':
                self._show_stats()
                continue
            elif scammer_msg.lower() == '/test':
                self._run_tests()
                continue
            elif scammer_msg.lower() == '/clear':
                self.conversation_history = []
                print("Conversation cleared")
                continue
            elif scammer_msg.lower() == '/save':
                self._save_conversation()
                continue
            elif not scammer_msg:
                continue

            # Generate response
            start_time = time.time()
            response = self.model.generate_response(scammer_msg)
            response_time = time.time() - start_time

            # Update stats
            self.stats['conversations'] += 1
            self.stats['avg_response_time'] = (
                (self.stats['avg_response_time'] * (self.stats['conversations'] - 1) + response_time) /
                self.stats['conversations']
            )

            # Detect if this is a scam (it always is)
            self.stats['scams_detected'] += 1

            # Save to history
            self.conversation_history.append({
                'scammer': scammer_msg,
                'victim': response,
                'time': response_time
            })

            # Print response
            print(f"Victim: {response}\n")

            # Show response time for first few
            if self.stats['conversations'] <= 5:
                print(f"   [Response time: {response_time:.2f}s]\n")

    def _show_stats(self):
        """Show chat statistics"""
        print("\n" + "="*50)
        print("CHAT STATISTICS")
        print("="*50)
        print(f"   Conversations: {self.stats['conversations']}")
        print(f"   Scams detected: {self.stats['scams_detected']}")
        print(f"   Avg response time: {self.stats['avg_response_time']:.2f}s")
        print(f"   History length: {len(self.conversation_history)}")
        print("="*50 + "\n")

    def _run_tests(self):
        """Run test cases"""
        print("\nRunning test cases...\n")

        test_scams = [
            "You won $10 million lottery! Send $500 to claim.",
            "I love you, need $800 for visa to meet you.",
            "Your computer has a virus. Pay $299 for repair.",
            "I have $15 million inheritance for you.",
            "URGENT: Your account will be closed.",
            "Microsoft called about your computer.",
            "You have a package waiting, pay $2.99.",
            "Your PayPal account is limited.",
            "Investment opportunity - 500% returns.",
            "IRS notice - you owe back taxes."
        ]

        for scam in test_scams:
            response = self.model.generate_response(scam)
            print(f"Scammer: {scam[:50]}...")
            print(f"Victim:  {response}")
            print()

    def _save_conversation(self):
        """Save conversation to file"""
        import json
        from datetime import datetime

        filename = f"conversation_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"

        with open(filename, 'w') as f:
            json.dump({
                'timestamp': datetime.now().isoformat(),
                'conversation': self.conversation_history,
                'stats': self.stats
            }, f, indent=2)

        print(f"Conversation saved to {filename}")

def main():
    """Main entry point"""
    import sys

    # Parse command line arguments
    model_path = Config.MODEL_SAVE_PATH
    if len(sys.argv) > 1:
        model_path = sys.argv[1]

    # Start chat
    chat_interface = UltimateChat(model_path)

    try:
        chat_interface.chat()
    except KeyboardInterrupt:
        print("\n\nGoodbye! Stay safe from scams!")
    except Exception as e:
        print(f"\nError: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    main()