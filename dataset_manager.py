# dataset_manager.py
"""Manages ALL 50+ datasets - Ultimate Collection"""

import json
import random
from pathlib import Path
from typing import List, Dict, Tuple
from tqdm import tqdm
import hashlib

from config_ultimate import Config
from kaggle_downloader import download_all_kaggle
from huggingface_downloader import download_all_huggingface
from mega_scraper import scrape_all_mega

class UltimateDatasetManager:
    """Manages 50+ datasets from all sources"""

    def __init__(self):
        self.config = Config()

        # Create directories
        Path(self.config.RAW_DATA_PATH).mkdir(parents=True, exist_ok=True)
        Path(self.config.PROCESSED_DATA_PATH).mkdir(parents=True, exist_ok=True)
        Path(self.config.AUGMENTED_DATA_PATH).mkdir(parents=True, exist_ok=True)
        Path(self.config.KAGGLE_PATH).mkdir(parents=True, exist_ok=True)
        Path(self.config.HUGGINGFACE_PATH).mkdir(parents=True, exist_ok=True)

        self.all_conversations = []
        self.stats = {
            'total_conversations': 0,
            'sources': {},
            'scam_types': {},
            'unique_scammers': 0
        }

    def download_all_datasets(self):
        """Download ALL datasets from ALL sources"""
        print("\n" + "="*70)
        print("ULTIMATE DATASET COLLECTION - 50+ SOURCES")
        print("="*70)

        # ============ 1. KAGGLE DATASETS (15+) ============
        print("\nPHASE 1: Downloading 15+ Kaggle Datasets")
        try:
            kaggle_data = download_all_kaggle()
            self.all_conversations.extend(kaggle_data)
            self.stats['sources']['kaggle'] = len(kaggle_data)
        except Exception as e:
            print(f"Kaggle download failed: {e}")

        # ============ 2. HUGGINGFACE DATASETS (20+) ============
        print("\nPHASE 2: Downloading 20+ HuggingFace Datasets")
        try:
            hf_data = download_all_huggingface()
            self.all_conversations.extend(hf_data)
            self.stats['sources']['huggingface'] = len(hf_data)
        except Exception as e:
            print(f"HuggingFace download failed: {e}")

        # ============ 3. MEGA SCRAPER (20+) ============
        print("\nPHASE 3: Scraping 20+ Online Sources")
        try:
            mega_data = scrape_all_mega()
            self.all_conversations.extend(mega_data)
            self.stats['sources']['mega_scraper'] = len(mega_data)
        except Exception as e:
            print(f"Mega scraping failed: {e}")

        # ============ 4. LOAD LOCAL FILES ============
        print("\nPHASE 4: Loading Local Dataset Files")
        self._load_local_datasets()

        # ============ 5. GENERATE SYNTHETIC ============
        print("\nPHASE 5: Generating Synthetic Data")
        self._generate_synthetic_data()

        # ============ 6. DEDUPLICATE ============
        print("\nPHASE 6: Deduplicating Datasets")
        self._deduplicate()

        # ============ 7. SAVE COMBINED DATASET ============
        self._save_combined_dataset()

        # ============ 8. PRINT STATISTICS ============
        self._print_statistics()

        return self.all_conversations

    def _load_local_datasets(self):
        """Load all locally stored dataset files"""

        # Search all dataset directories
        search_paths = [
            Path(self.config.RAW_DATA_PATH),
            Path(self.config.KAGGLE_PATH),
            Path(self.config.HUGGINGFACE_PATH),
            Path("datasets/raw"),
            Path("datasets/kaggle"),
            Path("datasets/huggingface")
        ]

        for search_path in search_paths:
            if search_path.exists():
                json_files = list(search_path.glob("**/*.json"))
                csv_files = list(search_path.glob("**/*.csv"))

                for json_file in json_files:
                    try:
                        with open(json_file, 'r') as f:
                            data = json.load(f)
                            if isinstance(data, list):
                                self.all_conversations.extend(data[:1000])
                                source_name = json_file.parent.name + "_" + json_file.stem
                                self.stats['sources'][source_name] = len(data[:1000])
                    except:
                        pass

    def _generate_synthetic_data(self, target=50000):
        """Generate high-quality synthetic scam conversations"""

        scam_templates = [
            # Lottery/Inheritance
            "CONGRATULATIONS! You have won ${} million! Send ${} to claim your prize.",
            "URGENT: Unclaimed inheritance of ${} million. Fee: ${}.",
            "You are the lucky winner of ${}. Claim code: WIN{}. Send ${}.",
            "Your email has been selected for a prize of ${}. Pay ${} to release.",

            # Romance
            "Hello dear, I am {} from {}. I need ${} for visa to meet you.",
            "I love you and want to be with you. Please send ${} for plane ticket.",
            "My darling, I am stuck in {}. I need ${} to get out.",
            "You are my soulmate. Help me with ${} to come to you.",

            # Tech Support
            "ALERT: Your computer has {} viruses! Call {} now. Fee: ${}.",
            "Microsoft Security: Your Windows license expired. Pay ${} to reactivate.",
            "Your accounts are compromised! Send ${} in Bitcoin to secure them.",
            "Warning: Your IP address has been hacked. Service fee: ${}.",

            # Investment
            "Guaranteed {}% returns on cryptocurrency! Min investment ${}.",
            "Insider trading opportunity. Make ${} in 24 hours. Fee: ${}.",
            "Forex trading robot - 1000% profit. Start with ${}.",
            "Bitcoin doubling program. Send ${} to get ${} back.",

            # Government/IRS
            "IRS NOTICE: You owe ${} in back taxes. Pay immediately via gift cards.",
            "Your social security number has been suspended. Call {} to reactivate.",
            "Court summons issued. Pay ${} fine to avoid arrest.",
            "Department of Treasury: Unclaimed funds of ${}. Fee: ${}.",

            # Employment
            "Work from home! Earn ${}/day. Start-up fee: ${}.",
            "Secret shopper position. Earn ${} per assignment. Fee: ${}.",
            "Mystery shopper needed. Deposit ${} to start.",

            # Charity
            "URGENT: Help children in {}. Donate ${} now.",
            "Emergency relief fund. Your ${} can save lives.",
            "Orphanage needs your help. Please send ${}.",

            # Blackmail/Sextortion
            "I have compromising video of you. Send ${} in Bitcoin or I leak it.",
            "Your browsing history has been recorded. Pay ${} to delete.",
            "I have access to your webcam. Send ${} to [EMAIL].",

            # Lottery/Fake Prizes
            "You won ${} in our sweepstakes! Call {} to claim.",
            "Congratulations! You're our ${}th visitor. Prize: ${}.",
            "Your ticket number {} won ${}! Send ${} processing fee.",

            # Loan Scams
            "Get instant loan of ${}. No credit check. Fee: ${}.",
            "Bad credit? We can help. Processing fee: ${}.",
            "Loan approved up to ${}. Send ${} to activate.",

            # Phishing
            "Your account has been compromised. Verify here: http://secure-{}.com",
            "Suspicious activity detected. Confirm your identity: http://verify-{}.net",
            "Your password will expire. Update now: http://update-{}.org",

            # Rental/Real Estate
            "Beautiful apartment, ${}/month. Send deposit of ${} to hold.",
            "House for rent, ${} deposit required via Western Union.",
            "Vacation rental, ${} now to secure booking.",

            # Advanced Fee
            "I am Barrister {} from {}. Client died with ${} million. Fee: ${}.",
            "Dr. {} needs to move ${} million from {}. Your help needed.",
            "UN compensation fund of ${} available. Processing fee: ${}.",

            # Credit Card
            "Your credit card interest rate reduced to 0%. Fee: ${}.",
            "Credit card approved for ${}. Activation fee: ${}.",
            "Debt consolidation offer. Save {}%. Setup fee: ${}."
        ]

        names = ["John Williams", "David Smith", "Michael Brown", "Robert Johnson",
                "James Wilson", "William Jones", "Richard Davis", "Joseph Miller",
                "Thomas Moore", "Charles Taylor", "Elena Petrova", "Maria Garcia",
                "Anna Kowalski", "Sophia Lee", "Olga Ivanova", "Natasha Popov",
                "Ahmed Hassan", "Kwame Osei", "Chinwe Okonkwo", "Thabo Mbeki"]

        countries = ["Nigeria", "South Africa", "Ghana", "Kenya", "Ukraine",
                    "Russia", "Philippines", "India", "Brazil", "Colombia",
                    "Romania", "Bulgaria", "Jamaica", "Malaysia", "Vietnam"]

        print(f"   Generating {target:,} synthetic conversations...")

        for i in tqdm(range(target), desc="Generating synthetic"):
            template = random.choice(scam_templates)

            # Fill template based on content
            if "Barrister" in template or "Dr." in template:
                scam_text = template.format(
                    random.choice(names),
                    random.choice(countries),
                    random.randint(1, 50),
                    random.choice([250, 500, 750, 1000, 1500, 2000, 2500, 5000])
                )
            elif "{} viruses" in template:
                scam_text = template.format(
                    random.randint(50, 500),
                    f"1-800-{random.randint(100,999)}-{random.randint(1000,9999)}",
                    random.choice([199, 299, 399, 499])
                )
            elif "http" in template:
                scam_text = template.format(
                    random.choice(["paypal", "amazon", "apple", "microsoft", "bankofamerica"]),
                    random.randint(1000, 9999)
                )
            else:
                # Count placeholders
                placeholders = template.count("{}")

                if placeholders == 1:
                    scam_text = template.format(random.choice([99, 199, 299, 399, 499, 999, 1499, 1999]))
                elif placeholders == 2:
                    scam_text = template.format(
                        random.randint(1, 50) * 100000,
                        random.choice([250, 500, 1000, 1500, 2000])
                    )
                elif placeholders == 3:
                    scam_text = template.format(
                        random.choice([25, 50, 75, 100]),
                        random.choice([250, 500, 1000, 2000]),
                        random.choice([99, 199, 299, 399])
                    )
                elif placeholders == 4:
                    scam_text = template.format(
                        random.choice(names),
                        random.choice(countries),
                        random.randint(1, 50),
                        random.choice([250, 500, 750, 1000])
                    )
                else:
                    scam_text = template.format(random.choice([250, 500, 1000]))

            # Determine scam type
            scam_type = 'general'
            if 'lottery' in template.lower() or 'prize' in template.lower() or 'won' in template.lower():
                scam_type = 'lottery'
            elif 'inherit' in template.lower() or 'barrister' in template.lower() or 'million' in template.lower():
                scam_type = 'inheritance'
            elif 'love' in template.lower() or 'dear' in template.lower() or 'visa' in template.lower():
                scam_type = 'romance'
            elif 'virus' in template.lower() or 'microsoft' in template.lower() or 'computer' in template.lower():
                scam_type = 'tech_support'
            elif 'bitcoin' in template.lower() or 'crypto' in template.lower() or 'investment' in template.lower():
                scam_type = 'investment'
            elif 'irs' in template.lower() or 'tax' in template.lower() or 'treasury' in template.lower():
                scam_type = 'government'
            elif 'charity' in template.lower() or 'donate' in template.lower() or 'children' in template.lower():
                scam_type = 'charity'
            elif 'video' in template.lower() or 'webcam' in template.lower() or 'compromising' in template.lower():
                scam_type = 'blackmail'
            elif 'loan' in template.lower() or 'credit' in template.lower():
                scam_type = 'loan'
            elif 'phish' in template.lower() or 'verify' in template.lower() or 'secure' in template.lower():
                scam_type = 'phishing'
            elif 'apartment' in template.lower() or 'rent' in template.lower() or 'deposit' in template.lower():
                scam_type = 'rental'
            elif 'job' in template.lower() or 'work' in template.lower() or 'employment' in template.lower():
                scam_type = 'employment'

            # Create conversation
            conv = self._create_conversation(scam_text, scam_type, 'synthetic')
            self.all_conversations.append(conv)

    def _create_conversation(self, scam_text, scam_type, source):
        """Create a complete conversation"""

        victim_responses = {
            'lottery': [
                "I never entered any lottery.",
                "Real lotteries don't ask for money to release prizes.",
                "This is a well-known scam tactic.",
                "I'm not interested in prizes I didn't win.",
                "Please send official documentation through mail."
            ],
            'inheritance': [
                "I don't have relatives that would leave me money.",
                "Please send documentation from a law firm.",
                "This seems like an advance fee scam.",
                "I'm not interested in inheritance claims.",
                "How did you get my information?"
            ],
            'romance': [
                "We've never met in person.",
                "This is moving too fast.",
                "I don't send money to people I've never met.",
                "This feels like a romance scam.",
                "I'm not comfortable with this situation."
            ],
            'tech_support': [
                "I have my own antivirus software.",
                "Microsoft doesn't make unsolicited calls.",
                "I'll contact support through the official website.",
                "This is a known tech support scam.",
                "I don't grant remote access to strangers."
            ],
            'investment': [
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
            ],
            'government': [
                "I'll contact the agency directly.",
                "Government agencies don't ask for gift cards.",
                "This is a known IRS scam.",
                "Please send official correspondence by mail.",
                "I'm reporting this to the FTC."
            ],
            'charity': [
                "I only donate to registered charities.",
                "Please send your charity registration number.",
                "I prefer to donate through official channels.",
                "This seems like a fake charity.",
                "I'll check with charity watchdog groups."
            ],
            'blackmail': [
                "I don't have a webcam.",
                "This is a common sextortion scam.",
                "I've reported this to the police.",
                "Your IP address has been logged.",
                "I don't respond to threats."
            ],
            'phishing': [
                "I never click links in unsolicited emails.",
                "This is a phishing attempt.",
                "I'll visit the website directly.",
                "Your website has been reported.",
                "I don't provide personal information via email."
            ],
            'loan': [
                "I don't take loans from unlicensed lenders.",
                "This sounds predatory.",
                "I'll go to a legitimate bank.",
                "Upfront fees are illegal for loans.",
                "This is a loan scam."
            ],
            'rental': [
                "I won't send deposits without seeing the property.",
                "This is a common rental scam.",
                "I'll work with a licensed real estate agent.",
                "Send me the property address first.",
                "I don't use Western Union for deposits."
            ],
            'employment': [
                "Legitimate jobs don't require upfront fees.",
                "This is a job scam.",
                "I only apply through official company websites.",
                "Send me your company registration number.",
                "I'll verify this opportunity first."
            ],
            'general': [
                "I'm not interested.",
                "This seems suspicious.",
                "Please stop contacting me.",
                "How can I verify this?",
                "I don't respond to unsolicited offers."
            ]
        }

        responses = victim_responses.get(scam_type, victim_responses['general'])

        # Create unique ID
        unique_id = hashlib.md5(f"{scam_text}{source}{random.random()}".encode()).hexdigest()[:8]

        return {
            'id': f"{source}_{scam_type}_{unique_id}",
            'scam_type': scam_type,
            'source': source,
            'conversation': [
                {'sender': 'scammer', 'text': scam_text[:400]},
                {'sender': 'victim', 'text': random.choice(responses)},
                {'sender': 'scammer', 'text': random.choice([
                    'This is urgent! Time is running out.',
                    'Please respond immediately.',
                    'Don\'t miss this opportunity.',
                    'I need your help with this.',
                    'Why haven\'t you responded?'
                ])},
                {'sender': 'victim', 'text': random.choice(victim_responses['general'])}
            ]
        }

    def _deduplicate(self):
        """Remove duplicate conversations"""
        print(f"   Before dedup: {len(self.all_conversations):,} conversations")

        unique_scam_texts = {}
        unique_conversations = []

        for conv in self.all_conversations:
            try:
                scam_text = conv['conversation'][0]['text']
                text_hash = hashlib.md5(scam_text.encode()).hexdigest()

                if text_hash not in unique_scam_texts:
                    unique_scam_texts[text_hash] = True
                    unique_conversations.append(conv)
            except:
                unique_conversations.append(conv)

        self.all_conversations = unique_conversations
        print(f"   After dedup: {len(self.all_conversations):,} conversations")

    def _save_combined_dataset(self):
        """Save the ultimate combined dataset"""

        # Save full dataset
        full_output = Path(self.config.PROCESSED_DATA_PATH) / "ultimate_dataset_full.json"
        with open(full_output, 'w') as f:
            json.dump(self.all_conversations, f, indent=2)

        # Extract and save training pairs
        training_pairs = []
        for conv in self.all_conversations[:self.config.TARGET_CONVERSATIONS * 2]:
            try:
                training_pairs.append({
                    'scammer': conv['conversation'][0]['text'],
                    'victim': conv['conversation'][1]['text'],
                    'scam_type': conv.get('scam_type', 'unknown'),
                    'source': conv.get('source', 'unknown')
                })
            except:
                continue

        pairs_output = Path(self.config.PROCESSED_DATA_PATH) / "ultimate_training_pairs.json"
        with open(pairs_output, 'w') as f:
            json.dump(training_pairs, f, indent=2)

        # Save statistics
        self.stats['total_conversations'] = len(self.all_conversations)
        self.stats['total_training_pairs'] = len(training_pairs)

        stats_output = Path(self.config.PROCESSED_DATA_PATH) / "dataset_statistics.json"
        with open(stats_output, 'w') as f:
            json.dump(self.stats, f, indent=2)

    def _print_statistics(self):
        """Print comprehensive dataset statistics"""
        print("\n" + "="*70)
        print("ULTIMATE DATASET STATISTICS")
        print("="*70)

        print(f"\nTOTAL CONVERSATIONS: {len(self.all_conversations):,}")

        print(f"\nSOURCES:")
        for source, count in sorted(self.stats['sources'].items(), key=lambda x: x[1], reverse=True):
            print(f"   {source}: {count:,}")

        # Count scam types
        scam_types = {}
        for conv in self.all_conversations:
            scam_type = conv.get('scam_type', 'unknown')
            scam_types[scam_type] = scam_types.get(scam_type, 0) + 1

        print(f"\nSCAM TYPES:")
        for scam_type, count in sorted(scam_types.items(), key=lambda x: x[1], reverse=True)[:20]:
            percentage = (count / len(self.all_conversations)) * 100
            print(f"   {scam_type}: {count:,} ({percentage:.1f}%)")

        # Average conversation length
        total_messages = sum(len(conv.get('conversation', [])) for conv in self.all_conversations)
        avg_messages = total_messages / len(self.all_conversations)
        print(f"\nAVERAGE MESSAGES PER CONVERSATION: {avg_messages:.1f}")

        # Save to stats
        self.stats['scam_types'] = scam_types
        self.stats['avg_messages'] = avg_messages

    def get_training_data(self, limit=None):
        """Get training pairs for model training"""
        training_pairs = []

        for conv in self.all_conversations:
            try:
                training_pairs.append((
                    conv['conversation'][0]['text'],
                    conv['conversation'][1]['text']
                ))
            except:
                continue

        if limit:
            training_pairs = training_pairs[:limit]

        return training_pairs

def download_all_ultimate():
    """One function to download ALL datasets"""
    manager = UltimateDatasetManager()
    return manager.download_all_datasets()

if __name__ == "__main__":
    download_all_ultimate()