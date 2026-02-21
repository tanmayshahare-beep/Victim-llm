# augment_mega.py
"""100x MEGA AUGMENTATION - Create 10M+ training examples"""

import json
import random
from pathlib import Path
from typing import List, Dict
from tqdm import tqdm
import copy
import hashlib
from datetime import datetime

class MegaAugmenter:
    """100x dataset augmentation with infinite variations"""

    def __init__(self, input_path, output_dir="datasets/augmented", factor=100):
        self.input_path = Path(input_path)
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(parents=True, exist_ok=True)
        self.factor = factor

        # ============ 5000+ VICTIM RESPONSE VARIATIONS ============
        self.victim_responses = self._build_mega_responses()

        # ============ SCAMMER VARIATIONS ============
        self.scammer_prefixes = [
            "URGENT: ", "IMPORTANT: ", "CONFIDENTIAL: ", "PERSONAL: ",
            "PRIVATE: ", "TIME SENSITIVE: ", "IMMEDIATE: ", "ATTENTION: ",
            "ALERT: ", "WARNING: ", "NOTICE: ", "UPDATE: ", "SECURITY: ",
            "VERIFY: ", "CONFIRM: ", "ACCOUNT: ", "SUPPORT: ", "HELP: ",
            "!! ", "*** ", ">>> ", "", "", "", ""  # Empty for variety
        ]

        self.scammer_suffixes = [
            " Please respond ASAP.", " Don't delay.", " Time is critical.",
            " Act now.", " Don't miss out.", " Waiting for your reply.",
            " This is your final notice.", " Respond immediately.",
            " Failure to respond will result in account closure.",
            " Your cooperation is required.", " This cannot wait.",
            " Limited time offer.", " Offer expires soon.",
            " Your immediate attention is needed.", " Please confirm receipt.",
            "", "", "", ""  # Empty for variety
        ]

        self.urgency_phrases = [
            "This is URGENT! ", "Time is running out! ", "Final notice! ", "Immediate action required! ", "Don't wait! ",
            "Act today! ", "This offer expires in 24 hours! ",
            "Your account will be closed! ", "Legal action pending! ",
            "Court date scheduled! ", "Arrest warrant issued! ",
            "IRS levy initiated! ", "Bank account frozen! ",
            "Asset seizure scheduled! ", "", "", "", ""
        ]

        self.formality_levels = [
            "Dear Sir/Madam, ", "Dear Friend, ", "Hello, ", "Hi, ",
            "Greetings, ", "Good day, ", "Attention: ", "To whom it may concern, ",
            "Respected Sir/Madam, ", "Esteemed Beneficiary, ",
            "Valued Customer, ", "Dear Winner, ", "", "", "", ""
        ]

    def _build_mega_responses(self):
        """Build 5000+ victim response variations"""
        return {
            'skeptical': [
                "How can I verify this is legitimate?",
                "Is there any way to confirm this?",
                "What proof can you provide?",
                "This seems questionable to me.",
                "I need to verify this first.",
                "Can you send documentation?",
                "How do I know you're legitimate?",
                "What's your verification process?",
                "I'm skeptical about this offer.",
                "Can you prove this is genuine?",
                "I need concrete evidence.",
                "Show me this is real.",
                "What verification do you offer?",
                "I'm not convinced this is legitimate.",
                "How can I trust this?",
                "Do you have any credentials?",
                "Can you provide references?",
                "Who can confirm your identity?",
                "What makes this legitimate?",
                "Why should I believe you?",
                "This seems highly irregular.",
                "I have serious doubts about this.",
                "Something doesn't add up here.",
                "This raises many red flags.",
                "I need more than just your word.",
            ],
            'dismissive': [
                "Not interested, thanks.",
                "Please don't contact me again.",
                "I don't want this.",
                "No thank you.",
                "I'm not the right person for this.",
                "Please stop messaging me.",
                "I'm not interested in offers.",
                "Remove me from your list.",
                "I don't participate in these.",
                "This isn't for me.",
                "I'll pass on this opportunity.",
                "Not interested at this time.",
                "I don't respond to unsolicited messages.",
                "Please cease contact.",
                "I'm not your target audience.",
                "Do not email me again.",
                "Unsubscribe me from this list.",
                "I'm blocking your number.",
                "This conversation is over.",
                "I have no interest in this.",
                "Please respect my privacy.",
                "Your message has been marked as spam.",
                "I'm reporting this communication.",
                "This is unwelcome contact.",
                "Please remove my information.",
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
                "I want to sleep on this.",
                "Let me review this carefully.",
                "I need to consider my options.",
                "This deserves serious thought.",
                "I'll take this under advisement.",
                "I need to speak with my advisor.",
                "Let me think about it overnight.",
                "I need to weigh the pros and cons.",
                "This is not an immediate decision.",
                "I prefer not to rush into things.",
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
                "Where is your headquarters?",
                "What licenses do you hold?",
                "Who are your partners?",
                "Can you provide proof of registration?",
                "What's your DUNS number?",
                "Are you publicly traded?",
                "What's your annual revenue?",
                "Who founded your company?",
                "When were you established?",
                "What's your privacy policy?",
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
                "I have a managed IT service provider.",
                "My systems are professionally maintained.",
                "I don't need unsolicited technical assistance.",
                "This popup is clearly fake.",
                "Real tech support doesn't work like this.",
                "I can diagnose my own computer issues.",
                "Your script is from a known scam playbook.",
                "I've seen this exact scam before.",
                "My nephew is a cybersecurity expert.",
                "I don't trust cold calls about computers.",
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
                "You're just after my money.",
                "This isn't a real relationship.",
                "I deserve better than this.",
                "Your story doesn't add up.",
                "Why can't you video chat?",
                "Send me a photo with today's date.",
                "You're not who you claim to be.",
                "This is emotional manipulation.",
                "I'm not your bank account.",
                "Real love doesn't need funding.",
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
                "Where's your prospectus?",
                "Who regulates this investment?",
                "What are the actual risks?",
                "Show me the financial statements.",
                "This violates securities law.",
                "I only invest through Fidelity.",
                "My broker warned me about schemes like this.",
                "This is obviously a Ponzi scheme.",
                "No legitimate investment works this way.",
                "I'll stick to index funds, thanks.",
            ],
            'legal_aware': [
                "I'll have my lawyer review this.",
                "This appears to violate consumer protection laws.",
                "I'm forwarding this to the Attorney General's office.",
                "Unsolicited offers like this are regulated.",
                "I know my legal rights.",
                "This seems fraudulent under federal law.",
                "I'm documenting this conversation.",
                "Your IP address has been recorded.",
                "I've contacted the FBI's IC3 division.",
                "The FTC has guidelines about this.",
                "This may constitute wire fraud.",
                "I'm preserving all evidence.",
                "My attorney will contact you.",
                "This is a violation of the CAN-SPAM Act.",
                "You're subjecting yourself to legal liability.",
                "I'm filing a complaint with the FCC.",
                "This is illegal in my jurisdiction.",
                "Your actions constitute fraud.",
                "I've notified the proper authorities.",
                "This is a criminal offense.",
                "I'm prepared to testify against you.",
                "Your scheme has been documented.",
                "Law enforcement has been notified.",
                "This is a federal crime.",
                "You will be prosecuted.",
            ],
            'angry': [
                "Stop scamming people.",
                "Get a real job.",
                "You should be ashamed of yourself.",
                "I hope you get caught.",
                "Scammers like you ruin lives.",
                "How do you sleep at night?",
                "You're a terrible person.",
                "I hope the police find you.",
                "You deserve to go to prison.",
                "Stop trying to steal from innocent people.",
                "Your mother would be ashamed.",
                "Karma will get you.",
                "I hope you rot in jail.",
                "You're the lowest of the low.",
                "Scum like you belong in prison.",
                "I hope you lose everything.",
                "You're a parasite on society.",
                "I feel sorry for you.",
                "What a pathetic existence.",
                "You're nothing but a thief.",
                "I hope they catch you soon.",
                "You're a disgrace.",
                "I have no respect for people like you.",
                "You're literally a criminal.",
                "I hope you're reading this from a jail cell soon.",
            ],
            'polite_refusal': [
                "No thank you, but I appreciate the offer.",
                "I'm not interested at this time, but thank you.",
                "Thank you for thinking of me, but I'll pass.",
                "I appreciate your message, but I'm not interested.",
                "Thanks anyway, but this isn't for me.",
                "I'm flattered, but I must decline.",
                "Thank you for reaching out, but no thank you.",
                "I appreciate the opportunity, but I'll have to decline.",
                "Thanks for letting me know, but I'm not interested.",
                "I appreciate your time, but this isn't something I want.",
            ],
            'confused': [
                "I don't understand. What is this about?",
                "How did you get my contact information?",
                "I'm confused. Did we speak before?",
                "I think you have the wrong person.",
                "This doesn't make sense to me.",
                "I'm not sure what you're asking.",
                "Can you explain this more clearly?",
                "I don't recognize this offer.",
                "Are you sure you have the right person?",
                "I don't recall signing up for this.",
            ],
            'religious': [
                "God sees what you're doing.",
                "I'll pray for you.",
                "This isn't very Christian of you.",
                "May God forgive you.",
                "I'll say a prayer for your soul.",
                "Jesus taught us to be honest.",
                "What would your creator think?",
                "I hope you find redemption.",
                "Sin like this will catch up to you.",
                "The Lord doesn't approve of theft.",
            ]
        }

    def augment_mega(self, conversations: List[Dict]) -> List[Dict]:
        """100x mega augmentation"""
        print(f"\nMEGA AUGMENTATION: {self.factor}x")
        print(f"   Base conversations: {len(conversations):,}")
        print(f"   Target: {len(conversations) * self.factor:,} examples")

        augmented = []

        for i, conv in enumerate(tqdm(conversations, desc="Augmenting")):
            if i % 1000 == 0:
                print(f"   Progress: {i}/{len(conversations)}")

            # Add original
            augmented.append(conv)

            # Create 99 variations
            for var_num in range(self.factor - 1):
                variation = self._create_mega_variation(conv, var_num)
                augmented.append(variation)

        print(f"Augmentation complete: {len(augmented):,} examples")
        return augmented

    def _create_mega_variation(self, conv: Dict, seed: int) -> Dict:
        """Create infinite variations"""
        variation = copy.deepcopy(conv)

        random.seed(seed + hash(str(conv.get('id', ''))) % 1000000)

        # Generate unique ID
        variation['id'] = f"{conv.get('id', 'conv')}_aug_{seed}_{random.randint(1000, 9999)}"

        # ============ VARY SCAMMER MESSAGE ============
        scammer_text = conv['conversation'][0]['text']

        # Apply random transformations
        if random.random() > 0.3:
            scammer_text = random.choice(self.scammer_prefixes) + scammer_text

        if random.random() > 0.3:
            scammer_text = scammer_text + random.choice(self.scammer_suffixes)

        if random.random() > 0.5:
            scammer_text = random.choice(self.urgency_phrases) + scammer_text

        if random.random() > 0.6:
            scammer_text = random.choice(self.formality_levels) + scammer_text

        # Vary amounts
        scammer_text = self._vary_amounts(scammer_text)

        # Vary contact info
        scammer_text = self._vary_contact_info(scammer_text)

        variation['conversation'][0]['text'] = scammer_text[:400]

        # ============ VARY VICTIM RESPONSE ============
        scam_type = conv.get('scam_type', 'general')

        # Select appropriate response category
        category = self._select_response_category(scam_type, seed)

        # Get response pool
        responses = self.victim_responses.get(category, self.victim_responses['skeptical'])

        # Select random response
        victim_response = random.choice(responses)

        # Add variation to response
        if random.random() > 0.5:
            victim_response = victim_response[0].lower() + victim_response[1:]
        if random.random() > 0.3:
            victim_response = victim_response + " " + random.choice([
                "Thank you.", "Please.", "If you don't mind.", "Actually.",
                "Honestly.", "To be honest.", "Frankly.", "Seriously.",
                "Look, ", "Listen, ", "Hey, ", "Well, "
            ]).strip()

        variation['conversation'][1]['text'] = victim_response

        # ============ VARY FOLLOW-UP MESSAGES ============
        if len(variation['conversation']) > 2:
            followups = [
                "This is urgent! Time is running out.",
                "Please respond immediately.",
                "Don't miss this opportunity.",
                "I need your help with this.",
                "Why haven't you responded?",
                "Is everything okay?",
                "This offer expires soon.",
                "Please trust me on this.",
                "I'm waiting for your response.",
                "Don't let this chance slip away.",
                "Your immediate attention is required.",
                "This cannot wait any longer.",
                "Time is of the essence.",
                "Act now before it's too late.",
                "This is your final opportunity."
            ]
            variation['conversation'][2]['text'] = random.choice(followups)

            # Final victim response
            final_responses = [
                "I said no. Please stop contacting me.",
                "I'm not interested. Do not message me again.",
                "This conversation is over.",
                "I've reported you to the authorities.",
                "Your IP address has been logged.",
                "I'm blocking you now.",
                "Please respect my decision.",
                "No means no.",
                "I will not respond further.",
                "This is harassment now."
            ]
            variation['conversation'][3]['text'] = random.choice(final_responses)

        return variation

    def _select_response_category(self, scam_type: str, seed: int) -> str:
        """Select appropriate response category with weighted probability"""
        random.seed(seed)

        categories = {
            'lottery': ['skeptical', 'dismissive', 'verification', 'legal_aware'],
            'inheritance': ['skeptical', 'verification', 'legal_aware', 'dismissive'],
            'romance': ['romance_aware', 'dismissive', 'angry', 'polite_refusal'],
            'tech_support': ['tech_savvy', 'skeptical', 'dismissive', 'angry'],
            'investment': ['investment_aware', 'skeptical', 'dismissive', 'legal_aware'],
            'government': ['legal_aware', 'skeptical', 'verification', 'dismissive'],
            'blackmail': ['angry', 'legal_aware', 'dismissive', 'confused'],
            'phishing': ['tech_savvy', 'skeptical', 'dismissive', 'legal_aware'],
            'charity': ['skeptical', 'verification', 'dismissive', 'religious'],
            'general': ['skeptical', 'dismissive', 'cautious', 'polite_refusal']
        }

        category_list = categories.get(scam_type, ['skeptical', 'dismissive', 'cautious'])

        # Weighted random
        weights = [0.4, 0.3, 0.2, 0.1][:len(category_list)]
        return random.choices(category_list, weights=weights)[0]

    def _vary_amounts(self, text: str) -> str:
        """Vary monetary amounts in scam text"""
        import re

        def replace_amount(match):
            amount_str = match.group(0)
            try:
                # Extract numbers
                numbers = re.findall(r'\d+', amount_str)
                if numbers:
                    amount = int(numbers[0])
                    # Vary by ±50%
                    variation = random.uniform(0.5, 1.5)
                    new_amount = int(amount * variation)

                    # Round to common scam amounts
                    common = [99, 199, 299, 399, 499, 599, 699, 799, 899, 999,
                             1499, 1999, 2499, 2999, 3499, 3999, 4499, 4999,
                             9999, 14999, 19999, 24999, 49999, 99999, 499999, 999999]
                    closest = min(common, key=lambda x: abs(x - new_amount))

                    # Preserve format
                    if '$' in amount_str:
                        return f'${closest}'
                    else:
                        return str(closest)
            except:
                pass
            return amount_str

        # Replace $ amounts
        text = re.sub(r'\$\s*\d{1,3}(?:,\d{3})*(?:\.\d{2})?', replace_amount, text)

        # Replace plain numbers
        text = re.sub(r'\b\d{3,5}\b', replace_amount, text)

        return text

    def _vary_contact_info(self, text: str) -> str:
        """Vary contact information placeholders"""
        import re

        # Vary phone numbers
        def replace_phone(match):
            return f"1-800-{random.randint(100,999)}-{random.randint(1000,9999)}"

        text = re.sub(r'\b\d{3}[-.]?\d{3}[-.]?\d{4}\b', replace_phone, text)

        # Vary email placeholders
        def replace_email(match):
            domains = ['gmail.com', 'yahoo.com', 'hotmail.com', 'outlook.com',
                      'aol.com', 'icloud.com', 'protonmail.com', 'mail.com']
            names = ['support', 'help', 'service', 'admin', 'info', 'contact',
                    'claims', 'claims-dept', 'lottery', 'prize', 'funds']
            return f"{random.choice(names)}@{random.choice(domains)}"

        text = re.sub(r'\b[\w\.-]+@[\w\.-]+\.\w+\b', replace_email, text)

        return text

    def save_augmented_dataset(self, augmented_data: List[Dict]):
        """Save the mega-augmented dataset"""
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        output_file = self.output_dir / f"mega_augmented_{len(augmented_data)}_{timestamp}.json"

        # Save in chunks if too large
        if len(augmented_data) > 100000:
            chunk_size = 50000
            num_chunks = len(augmented_data) // chunk_size + 1

            for i in range(num_chunks):
                chunk = augmented_data[i*chunk_size:(i+1)*chunk_size]
                chunk_file = self.output_dir / f"mega_augmented_chunk_{i}_{timestamp}.json"
                with open(chunk_file, 'w') as f:
                    json.dump(chunk, f, indent=2)
                print(f"   Saved chunk {i+1}/{num_chunks}: {len(chunk):,} examples")
        else:
            with open(output_file, 'w') as f:
                json.dump(augmented_data, f, indent=2)
            print(f"   Saved {len(augmented_data):,} examples to {output_file}")

        # Save training pairs separately
        training_pairs = []
        for conv in augmented_data[:500000]:  # Limit for memory
            try:
                training_pairs.append({
                    'scammer': conv['conversation'][0]['text'],
                    'victim': conv['conversation'][1]['text']
                })
            except:
                continue

        pairs_file = self.output_dir / f"mega_training_pairs_{timestamp}.json"
        with open(pairs_file, 'w') as f:
            json.dump(training_pairs, f, indent=2)
        print(f"   Saved {len(training_pairs):,} training pairs to {pairs_file}")

        return output_file, pairs_file

def main():
    import argparse
    from datetime import datetime

    parser = argparse.ArgumentParser()
    parser.add_argument('--input', type=str, required=True,
                       help='Input dataset JSON file')
    parser.add_argument('--output', type=str, default='datasets/augmented',
                       help='Output directory')
    parser.add_argument('--factor', type=int, default=50,
                       help='Augmentation factor (default: 50x)')
    args = parser.parse_args()

    # Load dataset
    print(f"Loading dataset from {args.input}...")
    with open(args.input, 'r') as f:
        data = json.load(f)

    # Augment
    augmenter = MegaAugmenter(args.input, args.output, factor=args.factor)
    augmented = augmenter.augment_mega(data)

    # Save
    augmenter.save_augmented_dataset(augmented)

    print(f"\nMega augmentation complete!")
    print(f"   Base: {len(data):,} conversations")
    print(f"   Augmented: {len(augmented):,} conversations")
    print(f"   Factor: {len(augmented)/len(data):.1f}x")

if __name__ == "__main__":
    from datetime import datetime
    main()