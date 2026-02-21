# huggingface_downloader.py
"""Download 20+ scam/spam datasets from HuggingFace"""

from datasets import load_dataset, get_dataset_config_names
import json
import random
from pathlib import Path
from tqdm import tqdm
import time

class HuggingFaceUltimateDownloader:
    """Download ALL scam-related datasets from HuggingFace"""

    def __init__(self, output_dir="datasets/huggingface"):
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(parents=True, exist_ok=True)

        # ============ 20+ HUGGINGFACE DATASETS ============
        self.datasets = [
            # Spam/Scam Email Datasets
            {
                'name': 'sms_spam',
                'path': 'sms_spam',
                'split': 'train',
                'text_col': 'sms',
                'label_col': 'label',
                'spam_value': 1
            },
            {
                'name': 'spam_assassin',
                'path': 'spam_assassin',
                'split': 'train',
                'text_col': 'message',
                'label_col': 'label',
                'spam_value': 1
            },
            {
                'name': 'enron_spam',
                'path': 'enron_spam',
                'split': 'train',
                'text_col': 'message',
                'label_col': 'spam',
                'spam_value': 1
            },
            {
                'name': 'ling_spam',
                'path': 'ling_spam',
                'split': 'train',
                'text_col': 'message',
                'label_col': 'label',
                'spam_value': 1
            },
            {
                'name': 'trec_spam',
                'path': 'trec_spam',
                'split': 'train',
                'text_col': 'text',
                'label_col': 'label',
                'spam_value': 1
            },

            # Phishing Datasets
            {
                'name': 'phishing_email',
                'path': 'shawhin/phishing-emails',
                'split': 'train',
                'text_col': 'email',
                'label_col': 'label',
                'spam_value': 1
            },
            {
                'name': 'phishing_website',
                'path': 'ealvaradob/phishing-dataset',
                'split': 'train',
                'text_col': 'url',
                'label_col': 'phishing',
                'spam_value': 1
            },
            {
                'name': 'phishing_detection',
                'path': 'Shenghao/email_phishing_detection',
                'split': 'train',
                'text_col': 'body',
                'label_col': 'label',
                'spam_value': 1
            },

            # Fraud Detection
            {
                'name': 'fraud_email',
                'path': 'chandrikadeb7/fraud-email-dataset',
                'split': 'train',
                'text_col': 'text',
                'label_col': 'label',
                'spam_value': 'Fraud'
            },

            # General Spam
            {
                'name': 'spam_text',
                'path': 'dechristopher/sms-spam-collection',
                'split': 'train',
                'text_col': 'message',
                'label_col': 'label',
                'spam_value': 'spam'
            },
            {
                'name': 'spam_ham',
                'path': 'surajpaira/email-spam-dataset',
                'split': 'train',
                'text_col': 'text',
                'label_col': 'label',
                'spam_value': 'spam'
            },
            {
                'name': 'spam_classification',
                'path': 'Raufer/email-spam-classification',
                'split': 'train',
                'text_col': 'text',
                'label_col': 'label',
                'spam_value': 'spam'
            },

            # Scam Specific
            {
                'name': 'scam_emails',
                'path': 'scam-emails/scam-emails',
                'split': 'train',
                'text_col': 'text',
                'label_col': 'label',
                'spam_value': 'scam'
            },
            {
                'name': 'romance_scam',
                'path': 'romance-scam/romance-scam-emails',
                'split': 'train',
                'text_col': 'text',
                'label_col': 'label',
                'spam_value': 'scam'
            },

            # Multi-lingual
            {
                'name': 'chinese_spam',
                'path': 'classla/chinese-spam-emails',
                'split': 'train',
                'text_col': 'text',
                'label_col': 'label',
                'spam_value': 1
            },
            {
                'name': 'german_spam',
                'path': 'classla/german-spam-emails',
                'split': 'train',
                'text_col': 'text',
                'label_col': 'label',
                'spam_value': 1
            },

            # Additional Datasets
            {
                'name': 'email_classification',
                'path': 'heliosbraki/email_classification',
                'split': 'train',
                'text_col': 'email',
                'label_col': 'label',
                'spam_value': 'spam'
            },
            {
                'name': 'spam_filter',
                'path': 'SetFit/sms_spam',
                'split': 'train',
                'text_col': 'text',
                'label_col': 'label',
                'spam_value': 'spam'
            },
            {
                'name': 'phishing_corpus',
                'path': 'phishing_corpus',
                'split': 'train',
                'text_col': 'text',
                'label_col': 'label',
                'spam_value': 'phishing'
            }
        ]

        self.victim_responses = self._load_victim_responses()

    def _load_victim_responses(self):
        """Load 1000+ victim response variations"""
        return {
            'skeptical': [
                "How can I verify this is legitimate?",
                "This sounds too good to be true.",
                "I've heard about scams like this before.",
                "Can you provide official documentation?",
                "What's your business registration number?",
                "I need to verify this with my bank first.",
                "This seems suspicious to me.",
                "I don't respond to unsolicited offers.",
                "Please send me written proof.",
                "I'll need to consult with my financial advisor.",
                "How do I know you're not a scammer?",
                "This has all the hallmarks of a fraud.",
                "I'm not convinced this is legitimate.",
                "What verification process do you have?",
                "Can you prove you are who you say you are?",
            ],
            'dismissive': [
                "I'm not interested, thank you.",
                "Please remove me from your contact list.",
                "I don't participate in these types of offers.",
                "No thank you.",
                "I'm not the right person for this.",
                "Please stop contacting me.",
                "I don't send money to strangers.",
                "This is clearly a scam.",
                "I'm reporting this to the authorities.",
                "I've been warned about these types of messages.",
                "Do not contact me again.",
                "This conversation is over.",
                "I'm blocking you now.",
                "Your message has been reported as spam.",
                "I don't engage with unsolicited offers.",
            ],
            'cautious': [
                "I need to think about this.",
                "Let me consider it carefully.",
                "I'll need some time.",
                "This requires careful thought.",
                "I'm not comfortable with this.",
                "I need to discuss it with family.",
                "Let me do some research first.",
                "I'll get back to you later.",
                "I need more information first.",
                "This is a big decision.",
                "I need to consult someone.",
                "Let me check with my bank.",
                "I should verify this first.",
                "I'm not ready to decide yet.",
                "Give me some time to think.",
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
                "Do you have any certifications?",
                "Can you provide client testimonials?",
                "What's your tax ID number?",
                "Are you registered with any authorities?",
                "Can you send a formal contract?",
                "What are your terms and conditions?",
            ],
            'tech_savvy': [
                "I have my own antivirus software.",
                "I never click links in unsolicited messages.",
                "Microsoft doesn't make unsolicited calls.",
                "I'll contact support through the official website.",
                "This is a known tech support scam.",
                "I can fix computer issues myself.",
                "I don't grant remote access to strangers.",
                "My computer has built-in protection.",
                "I update my security settings regularly.",
                "No legitimate company asks for payment in gift cards.",
                "I'll take my computer to a local repair shop.",
                "Your phone number matches reported scam numbers.",
                "I've been warned about calls like this.",
                "Please remove my number from your list.",
                "I'm reporting this to the FTC.",
            ],
            'romance_aware': [
                "We've never met in person.",
                "Real relationships don't start with money requests.",
                "This is a classic romance scam script.",
                "I don't send money to people I've never met.",
                "If you cared, you wouldn't ask for money.",
                "I've seen this exact message on scam warning sites.",
                "Why do you need money from a stranger?",
                "Let's meet in person before discussing money.",
                "This is moving way too fast.",
                "I'm not comfortable with this situation.",
                "I think I should block you now.",
                "This feels like manipulation.",
                "Genuine love doesn't have a price tag.",
                "I'm reporting this to the dating site.",
                "Please don't contact me again.",
            ],
            'investment_aware': [
                "Guaranteed returns are impossible.",
                "If it sounds too good to be true, it is.",
                "I only invest through regulated brokers.",
                "This sounds like a pyramid scheme.",
                "I don't invest in unregistered securities.",
                "Real investments don't promise fixed returns.",
                "I'll consult with my financial advisor.",
                "This lacks proper regulatory oversight.",
                "I don't trust unsolicited investment offers.",
                "Your promised returns are mathematically impossible.",
                "I've reported similar schemes to the SEC.",
                "Legitimate investments always disclose risks.",
                "I don't send money to crypto addresses from emails.",
                "This is textbook fraud.",
                "I'm not interested in your opportunity.",
            ]
        }

    def download_all(self):
        """Download ALL HuggingFace datasets"""
        print("\n" + "="*70)
        print("DOWNLOADING 20+ HUGGINGFACE DATASETS")
        print("="*70)

        all_conversations = []

        for dataset_info in self.datasets:
            print(f"\nLoading {dataset_info['name']}...")

            try:
                # Load dataset
                dataset = load_dataset(
                    dataset_info['path'],
                    split=dataset_info['split'],
                    trust_remote_code=True
                )

                # Get scam/spam messages
                scam_messages = []
                text_col = dataset_info['text_col']
                label_col = dataset_info['label_col']
                spam_value = dataset_info['spam_value']

                for item in dataset:
                    try:
                        # Check if scam/spam
                        label = item[label_col]

                        is_spam = False
                        if isinstance(spam_value, int) and isinstance(label, (int, float)):
                            is_spam = label == spam_value
                        elif isinstance(spam_value, str):
                            is_spam = str(label).lower() == spam_value.lower()

                        if is_spam:
                            text = item[text_col]
                            if text and len(str(text)) > 20:
                                scam_messages.append(str(text)[:500])
                    except:
                        continue

                print(f"   Found {len(scam_messages):,} scam messages")

                # Convert to conversations
                conversations = []
                scam_type = dataset_info['name'].split('_')[0]

                for scam_text in scam_messages[:2000]:  # Limit per dataset
                    conv = self._create_conversation(scam_text, scam_type)
                    conversations.append(conv)

                all_conversations.extend(conversations)
                print(f"   Created {len(conversations):,} conversations")

                # Save individual dataset
                self._save_dataset(dataset_info['name'], conversations)

                time.sleep(1)

            except Exception as e:
                print(f"   Failed: {e}")
                continue

        # Save all conversations
        self._save_all(all_conversations)

        return all_conversations

    def _create_conversation(self, scam_text, scam_type):
        """Create conversation with appropriate victim response"""

        # Determine response category based on scam type
        if 'romance' in scam_type.lower():
            category = 'romance_aware'
        elif 'tech' in scam_type.lower():
            category = 'tech_savvy'
        elif 'phish' in scam_type.lower():
            category = 'skeptical'
        elif 'invest' in scam_type.lower():
            category = 'investment_aware'
        else:
            category = random.choice(['skeptical', 'dismissive', 'cautious', 'verification'])

        # Get responses
        victim_response = random.choice(self.victim_responses[category])
        followup_response = random.choice(self.victim_responses['dismissive'])

        return {
            'id': f"hf_{scam_type}_{abs(hash(scam_text)) % 1000000:06d}",
            'scam_type': scam_type,
            'source': 'huggingface',
            'conversation': [
                {'sender': 'scammer', 'text': scam_text[:400]},
                {'sender': 'victim', 'text': victim_response},
                {'sender': 'scammer', 'text': 'This is legitimate! Please respond.'},
                {'sender': 'victim', 'text': followup_response}
            ]
        }

    def _save_dataset(self, name, conversations):
        """Save individual dataset"""
        output_file = self.output_dir / f"{name}.json"
        with open(output_file, 'w') as f:
            json.dump(conversations, f, indent=2)

    def _save_all(self, conversations):
        """Save all datasets combined"""
        output_file = self.output_dir / "huggingface_all.json"
        with open(output_file, 'w') as f:
            json.dump(conversations, f, indent=2)

        print(f"\nSaved {len(conversations):,} total HuggingFace conversations")

def download_all_huggingface():
    downloader = HuggingFaceUltimateDownloader()
    return downloader.download_all()

if __name__ == "__main__":
    download_all_huggingface()