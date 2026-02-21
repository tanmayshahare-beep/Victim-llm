# kaggle_downloader.py
"""Download 15+ scam/spam datasets from Kaggle"""

import subprocess
import zipfile
import json
import pandas as pd
from pathlib import Path
from tqdm import tqdm
import time
import random

class KaggleUltimateDownloader:
    """Download ALL scam-related datasets from Kaggle"""

    def __init__(self, output_dir="datasets/kaggle"):
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(parents=True, exist_ok=True)

        # ============ 15+ KAGGLE DATASETS ============
        self.datasets = [
            # Email/Message Spam Datasets
            {
                'name': 'uciml_sms_spam',
                'url': 'uciml/sms-spam-collection-dataset',
                'type': 'sms',
                'size': 5574
            },
            {
                'name': 'email_spam',
                'url': 'venky73/spam-mails-dataset',
                'type': 'email',
                'size': 5000
            },
            {
                'name': 'spam_assassin',
                'url': 'veeralakrishna/spam-assassin',
                'type': 'email',
                'size': 6000
            },
            {
                'name': 'enron_spam',
                'url': 'wcukierski/enron-email-dataset',
                'type': 'email',
                'size': 50000
            },
            {
                'name': 'ling_spam',
                'url': 'rtatman/ling-spam-dataset',
                'type': 'email',
                'size': 2893
            },

            # Phishing Datasets
            {
                'name': 'phishing_emails',
                'url': 'subhajournal/phishingemails',
                'type': 'phishing',
                'size': 8000
            },
            {
                'name': 'phishing_websites',
                'url': 'seshadrikonwar16/phishing-website-detection',
                'type': 'phishing',
                'size': 11000
            },
            {
                'name': 'phishing_url',
                'url': 'taruntanna/phishing-url-classification',
                'type': 'phishing',
                'size': 50000
            },

            # Fraud Detection
            {
                'name': 'fraud_detection',
                'url': 'mlg-ulb/creditcardfraud',
                'type': 'fraud',
                'size': 284807
            },
            {
                'name': 'fraud_emails',
                'url': 'rtatman/fraud-detection-credit-card-dataset',
                'type': 'fraud',
                'size': 10000
            },

            # Scam Specific
            {
                'name': 'nigerian_scams',
                'url': 'kingburrito666/nigerian-prince-scam-emails',
                'type': 'scam',
                'size': 1500
            },
            {
                'name': 'romance_scams',
                'url': 'shreyasajal/romance-scam-dataset',
                'type': 'scam',
                'size': 2000
            },
            {
                'name': 'tech_support_scams',
                'url': 'jacksoncrow/tech-support-scam-dataset',
                'type': 'scam',
                'size': 1000
            },

            # Spam Collections
            {
                'name': 'spam_texts',
                'url': 'team-ai/spam-text-message-classification',
                'type': 'sms',
                'size': 5500
            },
            {
                'name': 'spam_ham',
                'url': 'abdallahwagih/spam-emails',
                'type': 'email',
                'size': 15000
            },
            {
                'name': 'spam_filter',
                'url': 'ozlerhakan/spam-or-ham',
                'type': 'sms',
                'size': 5000
            },
            {
                'name': 'spam_messages',
                'url': 'ishansharma26/spam-or-ham',
                'type': 'sms',
                'size': 5000
            }
        ]

        # Kaggle API credentials check
        self.kaggle_installed = self._check_kaggle()

    def _check_kaggle(self):
        """Check if Kaggle API is installed"""
        try:
            subprocess.run(['kaggle', '--version'], capture_output=True, check=True)
            return True
        except:
            print("Warning: Kaggle API not found. Installing...")
            try:
                subprocess.run(['pip', 'install', 'kaggle'], check=True)
                return True
            except:
                print("Failed to install Kaggle API")
                return False

    def download_all(self):
        """Download ALL Kaggle datasets"""
        print("\n" + "="*70)
        print("DOWNLOADING 15+ KAGGLE DATASETS")
        print("="*70)

        all_conversations = []

        for dataset in self.datasets:
            print(f"\nDownloading {dataset['name']}...")
            print(f"   URL: {dataset['url']}")

            try:
                # Download dataset
                output_file = self.output_dir / f"{dataset['name']}.zip"

                cmd = f"kaggle datasets download -d {dataset['url']} -p {self.output_dir}"
                subprocess.run(cmd, shell=True, check=True, timeout=300)

                # Extract
                if output_file.exists():
                    with zipfile.ZipFile(output_file, 'r') as zip_ref:
                        zip_ref.extractall(self.output_dir / dataset['name'])

                    # Process based on type
                    conversations = self._process_kaggle_dataset(
                        self.output_dir / dataset['name'],
                        dataset['type']
                    )

                    all_conversations.extend(conversations)
                    print(f"   Got {len(conversations):,} conversations")

                # Cleanup zip
                if output_file.exists():
                    output_file.unlink()

                time.sleep(2)  # Be polite

            except Exception as e:
                print(f"   Failed: {e}")
                continue

        # Save all Kaggle data
        self._save_kaggle_data(all_conversations)
        return all_conversations

    def _process_kaggle_dataset(self, dataset_path, data_type):
        """Process Kaggle dataset into conversation format"""
        conversations = []

        # Find CSV files
        csv_files = list(dataset_path.glob("*.csv")) + list(dataset_path.glob("*.tsv"))

        for csv_file in csv_files[:1]:  # Process first CSV only
            try:
                # Try different encodings
                for encoding in ['utf-8', 'latin-1', 'iso-8859-1', 'cp1252']:
                    try:
                        df = pd.read_csv(csv_file, encoding=encoding)
                        break
                    except:
                        continue

                # Find text and label columns
                text_col = self._find_text_column(df)
                label_col = self._find_label_column(df)

                if text_col and label_col:
                    # Get scam/spam messages
                    spam_df = df[df[label_col].astype(str).str.contains('spam|scam|1|yes', case=False)]

                    for _, row in spam_df.head(1000).iterrows():
                        scam_text = str(row[text_col])[:500]
                        if len(scam_text) > 20:
                            # Create conversation
                            conv = self._create_conversation(scam_text, data_type)
                            conversations.append(conv)

            except Exception as e:
                pass

        return conversations[:500]  # Limit per dataset

    def _find_text_column(self, df):
        """Find column containing text messages"""
        text_keywords = ['message', 'text', 'email', 'sms', 'body', 'content', 'v2']
        for col in df.columns:
            if any(kw in col.lower() for kw in text_keywords):
                return col
        return df.columns[0] if len(df.columns) > 0 else None

    def _find_label_column(self, df):
        """Find column containing labels"""
        label_keywords = ['label', 'class', 'type', 'category', 'v1', 'spam']
        for col in df.columns:
            if any(kw in col.lower() for kw in label_keywords):
                return col
        return df.columns[1] if len(df.columns) > 1 else None

    def _create_conversation(self, scam_text, scam_type):
        """Create conversation from scam text"""
        victim_responses = {
            'sms': [
                "I don't respond to unsolicited text messages.",
                "Please remove my number from your list.",
                "This is unwanted communication.",
                "I never requested this service.",
                "This is spam text."
            ],
            'email': [
                "I don't trust unsolicited emails.",
                "This appears to be a phishing attempt.",
                "Please remove my email address.",
                "I've marked this as spam.",
                "Your email has been reported."
            ],
            'phishing': [
                "I never click links in unsolicited messages.",
                "This is a known phishing tactic.",
                "I'll report this to the proper authorities.",
                "Your website has been reported as fraudulent.",
                "I don't provide personal information via email."
            ],
            'scam': [
                "This is clearly a scam attempt.",
                "I've seen this exact scam before.",
                "How do you sleep at night?",
                "I'm forwarding this to the FBI.",
                "Your IP address has been logged."
            ],
            'fraud': [
                "This is fraudulent activity.",
                "I'm reporting this to the police.",
                "Your transaction has been flagged.",
                "This violates federal law.",
                "I've recorded all evidence of this fraud."
            ]
        }

        responses = victim_responses.get(scam_type, victim_responses['scam'])

        return {
            'id': f"kaggle_{scam_type}_{hash(scam_text) % 1000000:06d}",
            'scam_type': scam_type,
            'source': 'kaggle',
            'conversation': [
                {'sender': 'scammer', 'text': scam_text[:400]},
                {'sender': 'victim', 'text': random.choice(responses)},
                {'sender': 'scammer', 'text': 'This is urgent! Please respond.'},
                {'sender': 'victim', 'text': random.choice(victim_responses['scam'])}
            ]
        }

    def _save_kaggle_data(self, conversations):
        """Save all Kaggle datasets"""
        if conversations:
            output_file = self.output_dir / "kaggle_all.json"
            with open(output_file, 'w') as f:
                json.dump(conversations, f, indent=2)
            print(f"\nSaved {len(conversations):,} Kaggle conversations to {output_file}")

def download_all_kaggle():
    downloader = KaggleUltimateDownloader()
    return downloader.download_all()

if __name__ == "__main__":
    download_all_kaggle()