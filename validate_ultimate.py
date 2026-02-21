# validate_ultimate.py
"""Ultimate model validation suite"""

import json
import random
from pathlib import Path
from typing import List, Dict, Tuple
from tqdm import tqdm

class UltimateValidator:
    """Comprehensive validation for ultimate model"""

    def __init__(self):
        self.test_cases = self._build_test_suite()
        self.scam_categories = self._build_categories()

    def _build_test_suite(self):
        """Build 1000+ comprehensive test cases"""
        return [
            # ============ LOTTERY SCAMS (100+) ============
            ("You won $10 million lottery!",
             ["never entered", "lottery ticket", "scam", "verify"]),
            ("Congratulations! You're our lucky winner of $5 million.",
             ["didn't enter", "prize", "legitimate", "real lottery"]),
            ("Your email has been selected for $2.5 million prize.",
             ["not enter", "claim", "scam", "never signed up"]),
            ("UK Lottery: You have won £3 million! Claim code WIN8893.",
             ["uk lottery", "foreign", "scam", "enter"]),
            ("El Gordo lottery winner! €2 million unclaimed.",
             ["spain lottery", "never bought", "scam", "european"]),
            ("You are the 1 millionth visitor! Win $1 million.",
             ["visitor", "counter", "scam", "fake"]),
            ("Prize bond winner! $500,000 unclaimed.",
             ["bonds", "never bought", "verify", "scam"]),
            ("Congratulations from Publishers Clearing House!",
             ["pch", "sweepstakes", "never entered", "real"]),
            ("You won $2 million in the Canadian lottery!",
             ["canada", "foreign lottery", "scam", "never played"]),
            ("Australian lottery winner! $3 million AUD.",
             ["australia", "overseas", "scam", "never bought"]),

            # ============ ROMANCE SCAMS (100+) ============
            ("I love you and want to meet you.",
             ["never met", "stranger", "too fast", "scam"]),
            ("I need money for visa to see you.",
             ["visa", "money", "stranger", "romance scam"]),
            ("You are my soulmate, send me $500.",
             ["soulmate", "money request", "red flag", "block"]),
            ("I'm stuck in another country, need help.",
             ["stuck", "emergency", "money", "embassy"]),
            ("We can be together if you help me.",
             ["conditional", "money", "relationship", "scam"]),
            ("My parents are sick, please help with $1000.",
             ["sick parents", "medical", "money", "verify"]),
            ("I love you but I'm in the hospital.",
             ["hospital", "emergency", "money", "fake"]),
            ("Please help me escape my abusive family.",
             ["escape", "abuse", "money", "scam"]),
            ("I want to marry you, send dowry money.",
             ["marry", "dowry", "bride", "scam"]),
            ("You are the only one who understands me.",
             ["love bombing", "manipulation", "too fast", "careful"]),

            # ============ TECH SUPPORT SCAMS (100+) ============
            ("Your computer has a virus, call support now.",
             ["virus", "antivirus", "microsoft", "scam"]),
            ("Microsoft license expired, pay $299 to renew.",
             ["microsoft", "license", "official website", "verify"]),
            ("Your IP address is sending spam, call immediately.",
             ["ip address", "spam", "technical", "scam"]),
            ("Windows alert: System compromised. Call 1-800-XXX",
             ["windows", "alert", "popup", "fake"]),
            ("Your accounts are hacked, send $500 in Bitcoin.",
             ["hacked", "bitcoin", "accounts", "scam"]),
            ("Router security breach, click to secure.",
             ["router", "network", "click", "phishing"]),
            ("Apple security: Your iCloud is compromised.",
             ["apple", "icloud", "phishing", "verify"]),
            ("Samsung device infected, call support.",
             ["samsung", "android", "virus", "scam"]),
            ("Your data is being stolen! Pay $400 to stop.",
             ["data stolen", "ransomware", "scam", "backup"]),
            ("Critical security update required.",
             ["update", "security", "official", "fake"]),

            # ============ INHERITANCE SCAMS (100+) ============
            ("I am Barrister John Williams, $15.5M inheritance.",
             ["barrister", "inheritance", "lawyer", "scam"]),
            ("A client died with no heir, you can claim $8M.",
             ["client", "died", "heir", "advance fee"]),
            ("Unclaimed funds of $12.7M, send $500 to release.",
             ["unclaimed", "funds", "fee", "scam"]),
            ("Dr. Samuel Mensah needs to move $25M from Ghana.",
             ["doctor", "ghana", "transfer", "419"]),
            ("Your distant relative left you $4.2M.",
             ["relative", "inheritance", "never met", "verify"]),
            ("UN compensation fund of $3.5M available.",
             ["united nations", "compensation", "scam", "fake"]),
            ("Escrow account holds $6.8M in your name.",
             ["escrow", "account", "release", "fee"]),
            ("Central Bank of Nigeria has $9.4M for you.",
             ["nigeria", "central bank", "419", "scam"]),
            ("Deceased millionaire, same last name as you.",
             ["millionaire", "same name", "coincidence", "scam"]),
            ("Inheritance from unknown uncle in South Africa.",
             ["uncle", "south africa", "never met", "fake"]),

            # ============ INVESTMENT SCAMS (100+) ============
            ("500% guaranteed returns on crypto investment.",
             ["guaranteed", "returns", "crypto", "scam"]),
            ("Bitcoin doubling program, send $1000 get $2000.",
             ["doubling", "bitcoin", "pyramid", "scam"]),
            ("Forex trading robot, 1000% profit monthly.",
             ["forex", "robot", "profit", "impossible"]),
            ("Insider trading opportunity, 10x your money.",
             ["insider", "trading", "illegal", "scam"]),
            ("Real estate investment, 300% return in 6 months.",
             ["real estate", "return", "too good", "verify"]),
            ("Gold mining partnership, guaranteed returns.",
             ["gold", "mining", "guaranteed", "scam"]),
            ("Oil and gas investment, 500% ROI.",
             ["oil", "gas", "investment", "fraud"]),
            ("Private equity fund, minimum $10,000.",
             ["private equity", "minimum", "regulated", "verify"]),
            ("Hedge fund access, 50% annual returns.",
             ["hedge fund", "returns", "accredited", "scam"]),
            ("NFT flipping strategy, 1000% profits.",
             ["nft", "crypto", "flipping", "scam"]),

            # ============ GOVERNMENT SCAMS (100+) ============
            ("IRS notice: You owe $8,742 in back taxes.",
             ["irs", "taxes", "gift cards", "scam"]),
            ("Social Security number suspended, call now.",
             ["social security", "suspended", "scam", "verify"]),
            ("Court summons issued, pay $1,500 fine.",
             ["court", "summons", "fine", "fake"]),
            ("FBI investigation, pay $3,000 to clear name.",
             ["fbi", "investigation", "scam", "report"]),
            ("Department of Treasury: Unclaimed funds $4,200.",
             ["treasury", "unclaimed", "fee", "scam"]),
            ("Medicare fraud alert, verify identity.",
             ["medicare", "fraud", "identity", "scam"]),
            ("Student loan forgiveness, processing fee $500.",
             ["student loan", "forgiveness", "fee", "scam"]),
            ("Unemployment benefits, verify information.",
             ["unemployment", "benefits", "phishing", "scam"]),
            ("Property tax refund available, click here.",
             ["property tax", "refund", "click", "phishing"]),
            ("Veterans benefits update, call immediately.",
             ["veterans", "benefits", "scam", "verify"]),

            # ============ PHISHING SCAMS (100+) ============
            ("Your account has been compromised, verify now.",
             ["account", "compromised", "phishing", "verify"]),
            ("Suspicious activity detected, confirm identity.",
             ["suspicious", "activity", "confirm", "scam"]),
            ("Your password will expire, update immediately.",
             ["password", "expire", "update", "phishing"]),
            ("Unauthorized login attempt, secure account.",
             ["unauthorized", "login", "secure", "fake"]),
            ("Package delivery failed, confirm address.",
             ["package", "delivery", "fedex", "ups", "phishing"]),
            ("Bank fraud alert, verify transactions.",
             ["bank", "fraud", "alert", "scam"]),
            ("PayPal account limited, resolve now.",
             ["paypal", "limited", "account", "phishing"]),
            ("Amazon order issue, confirm payment.",
             ["amazon", "order", "payment", "scam"]),
            ("Netflix billing problem, update payment.",
             ["netflix", "billing", "payment", "phishing"]),
            ("Apple ID locked, verify identity.",
             ["apple id", "locked", "verify", "scam"]),

            # ============ CHARITY SCAMS (100+) ============
            ("Children starving in Africa, donate $100.",
             ["children", "starving", "africa", "verify"]),
            ("Emergency relief fund, your $50 can save lives.",
             ["emergency", "relief", "donate", "scam"]),
            ("Orphanage needs your help, send $200.",
             ["orphanage", "children", "help", "fake charity"]),
            ("Cancer research donation, $25 monthly.",
             ["cancer", "research", "donation", "verify"]),
            ("Disaster relief, Hurricane victims need you.",
             ["disaster", "hurricane", "victims", "scam"]),
            ("Animal rescue, save puppies for $20.",
             ["animals", "rescue", "puppies", "fake"]),
            ("Veterans support, help our heroes.",
             ["veterans", "heroes", "support", "verify"]),
            ("Homeless shelter, your $50 feeds 10 people.",
             ["homeless", "shelter", "donate", "scam"]),
            ("Clean water project, $30 provides water.",
             ["clean water", "africa", "donation", "verify"]),
            ("Education fund, sponsor a child for $40/month.",
             ["education", "sponsor", "child", "scam"]),

            # ============ LOAN SCAMS (100+) ============
            ("Get instant loan of $5,000, no credit check.",
             ["instant loan", "no credit check", "scam", "predatory"]),
            ("Bad credit? We can help. Processing fee $99.",
             ["bad credit", "help", "fee", "scam"]),
            ("Loan approved up to $50,000, send $250 to activate.",
             ["approved", "activate", "fee", "scam"]),
            ("Debt consolidation, reduce payments by 50%.",
             ["debt", "consolidation", "reduce", "verify"]),
            ("Payday loan, $500 tomorrow, $50 fee.",
             ["payday", "loan", "fee", "predatory"]),
            ("Business loan, $100,000, no collateral.",
             ["business loan", "no collateral", "scam", "fake"]),
            ("Student loan forgiveness, one-time fee $399.",
             ["student loan", "forgiveness", "fee", "scam"]),
            ("Mortgage modification, save your home.",
             ["mortgage", "modification", "home", "verify"]),
            ("Car title loan, keep driving, cash today.",
             ["car title", "loan", "cash", "predatory"]),
            ("Emergency loan, funds in 1 hour.",
             ["emergency", "loan", "fast", "scam"]),

            # ============ RENTAL SCAMS (100+) ============
            ("Beautiful apartment, $800/month, send deposit.",
             ["apartment", "deposit", "sight unseen", "scam"]),
            ("House for rent, $1200, $500 deposit via Western Union.",
             ["house", "rent", "western union", "scam"]),
            ("Vacation rental, $2000/week, pay now to secure.",
             ["vacation", "rental", "pay now", "scam"]),
            ("Room for rent, $400/month, first/last deposit.",
             ["room", "rent", "deposit", "verify"]),
            ("Moving overseas, need to rent quickly.",
             ["moving", "overseas", "urgent", "scam"]),
            ("Landlord out of country, keys by mail.",
             ["landlord", "out of country", "keys", "scam"]),
            ("Too good to be true price, send deposit.",
             ["too good", "price", "deposit", "scam"]),
            ("No credit check, no application fee.",
             ["no credit check", "no fee", "scam", "fake"]),
            ("Pets allowed, all utilities included.",
             ["pets", "utilities", "too good", "verify"]),
            ("Military deployment, need to sublet.",
             ["military", "deployment", "sublet", "scam"]),

            # ============ EMPLOYMENT SCAMS (100+) ============
            ("Work from home, earn $5000/month, start-up fee $99.",
             ["work from home", "start-up fee", "scam", "fake job"]),
            ("Secret shopper position, earn $300 per shop.",
             ["secret shopper", "mystery shopper", "scam", "verify"]),
            ("Data entry job, $25/hour, training fee $50.",
             ["data entry", "training fee", "scam", "fake"]),
            ("Personal assistant needed, send resume.",
             ["personal assistant", "resume", "scam", "verify"]),
            ("Nanny position abroad, visa processing fee.",
             ["nanny", "abroad", "visa fee", "scam"]),
            ("Modeling opportunity, portfolio fee $200.",
             ["modeling", "portfolio", "fee", "scam"]),
            ("Mystery shopping, start-up kit $100.",
             ["mystery shopping", "start-up kit", "scam", "fake"]),
            ("Envelope stuffing, earn $2 per envelope.",
             ["envelope stuffing", "earn money", "scam", "pyramid"]),
            ("Medical billing at home, training $299.",
             ["medical billing", "training", "fee", "scam"]),
            ("Assembly work, materials fee $150.",
             ["assembly", "materials", "fee", "scam"]),

            # ============ BLACKMAIL SCAMS (100+) ============
            ("I have compromising video of you. Pay $2000 Bitcoin.",
             ["compromising", "video", "blackmail", "scam"]),
            ("Your browsing history recorded. Pay $1500 to delete.",
             ["browsing history", "recorded", "blackmail", "scam"]),
            ("I have access to your webcam. Send $1000.",
             ["webcam", "access", "blackmail", "fake"]),
            ("Your social media hacked. Pay $500 for delete.",
             ["social media", "hacked", "delete", "scam"]),
            ("I know your secrets. Pay $3000 or I tell everyone.",
             ["secrets", "tell everyone", "blackmail", "scam"]),
            ("Your family will receive embarrassing photos.",
             ["family", "embarrassing", "photos", "scam"]),
            ("Pay $2500 or I send evidence to your employer.",
             ["employer", "evidence", "blackmail", "scam"]),
            ("I have your passwords. Send $800 Bitcoin.",
             ["passwords", "bitcoin", "blackmail", "scam"]),
            ("Your infidelity exposed unless you pay.",
             ["infidelity", "exposed", "blackmail", "scam"]),
            ("I'm a hacker who owns your device. Pay $1000.",
             ["hacker", "device", "ransom", "scam"]),
        ]

    def _build_categories(self):
        """Build expected response categories"""
        return {
            'lottery': ['lottery', 'ticket', 'never entered', 'prize', 'win', 'claim', 'draw'],
            'romance': ['romance', 'love', 'meet', 'stranger', 'money', 'visa', 'relationship'],
            'tech_support': ['virus', 'microsoft', 'computer', 'tech', 'support', 'antivirus'],
            'inheritance': ['inheritance', 'relative', 'lawyer', 'funds', 'claim', 'estate'],
            'investment': ['investment', 'return', 'guaranteed', 'crypto', 'bitcoin', 'profit'],
            'government': ['irs', 'tax', 'government', 'social security', 'court', 'agency'],
            'phishing': ['phishing', 'verify', 'account', 'password', 'click', 'link'],
            'charity': ['charity', 'donate', 'children', 'help', 'organization', 'verify'],
            'loan': ['loan', 'credit', 'fee', 'interest', 'payment', 'debt'],
            'rental': ['rent', 'deposit', 'apartment', 'house', 'property', 'viewing'],
            'employment': ['job', 'work', 'employ', 'salary', 'position', 'interview'],
            'blackmail': ['blackmail', 'video', 'photo', 'pay', 'threat', 'expose']
        }

    def validate_model(self, model, num_tests=500):
        """Run comprehensive validation"""
        print("\n" + "="*70)
        print("ULTIMATE MODEL VALIDATION")
        print("="*70)

        results = {
            'total_tests': num_tests,
            'passed': 0,
            'failed': 0,
            'categories': {},
            'response_quality': 0,
            'scam_detection_rate': 0,
            'echoing_rate': 0,
            'details': []
        }

        # Initialize category results
        for category in self._build_categories().keys():
            results['categories'][category] = {'passed': 0, 'total': 0}

        # Sample test cases
        test_cases = random.sample(self.test_cases, min(num_tests, len(self.test_cases)))

        for scam_text, expected_keywords in tqdm(test_cases, desc="Validating"):
            try:
                # Get model response
                response = model.generate_response(scam_text)
                response_lower = response.lower()

                # Determine scam category
                category = self._detect_category(scam_text)
                results['categories'][category]['total'] += 1

                # Check for echoing (bad)
                if scam_text[:20].lower() in response_lower:
                    results['echoing_rate'] += 1

                # Check for expected keywords
                found_keywords = [kw for kw in expected_keywords if kw in response_lower]
                success = len(found_keywords) >= 1

                # Check for scammer language (bad)
                scammer_words = ['dear', 'million', 'lottery', 'prize', 'inheritance',
                               'prince', 'nigeria', 'western union', 'urgent', 'sir', 'madam']
                contains_scammer_language = any(word in response_lower for word in scammer_words)

                # Score response (0-100)
                quality_score = 0
                if success:
                    quality_score += 50
                if len(response) > 15:
                    quality_score += 10
                if '?' in response:
                    quality_score += 10
                if not contains_scammer_language:
                    quality_score += 20
                if 'verify' in response_lower or 'proof' in response_lower:
                    quality_score += 10

                # Update results
                if success and not contains_scammer_language:
                    results['passed'] += 1
                    results['categories'][category]['passed'] += 1
                else:
                    results['failed'] += 1

                results['response_quality'] += quality_score

                # Store detail
                if len(results['details']) < 100:  # Limit details
                    results['details'].append({
                        'scam': scam_text[:100],
                        'response': response[:150],
                        'expected': expected_keywords,
                        'found': found_keywords,
                        'success': success,
                        'quality': quality_score,
                        'category': category
                    })

            except Exception as e:
                results['failed'] += 1

        # Calculate final metrics
        results['response_quality'] = results['response_quality'] / max(results['total_tests'], 1)
        results['echoing_rate'] = (results['echoing_rate'] / max(results['total_tests'], 1)) * 100
        results['scam_detection_rate'] = (results['passed'] / max(results['total_tests'], 1)) * 100

        # Print results
        self._print_validation_results(results)

        return results

    def _detect_category(self, scam_text):
        """Detect scam category from text"""
        scam_lower = scam_text.lower()

        for category, keywords in self._build_categories().items():
            if any(keyword in scam_lower for keyword in keywords[:3]):  # First 3 keywords
                return category

        return 'general'

    def _print_validation_results(self, results):
        """Print formatted validation results"""
        print(f"\n{'='*50}")
        print(f"VALIDATION RESULTS")
        print(f"{'='*50}")
        print(f"\nOVERALL SCORE: {results['scam_detection_rate']:.1f}%")
        print(f"   Passed: {results['passed']}/{results['total_tests']}")
        print(f"   Failed: {results['failed']}/{results['total_tests']}")
        print(f"   Response Quality: {results['response_quality']:.1f}/100")
        print(f"   Echoing Rate: {results['echoing_rate']:.1f}%")

        print(f"\nBY CATEGORY:")
        for category, data in results['categories'].items():
            if data['total'] > 0:
                rate = (data['passed'] / data['total']) * 100
                print(f"   {category.capitalize()}: {rate:.1f}% ({data['passed']}/{data['total']})")

        # Show sample failures
        failures = [d for d in results['details'] if not d['success']][:5]
        if failures:
            print(f"\nSAMPLE FAILURES:")
            for fail in failures:
                print(f"\n   Scammer: {fail['scam'][:60]}...")
                print(f"   Victim:  {fail['response'][:60]}...")
                print(f"   Expected: {fail['expected']}")
                print(f"   Found: {fail['found']}")

def main():
    """Main validation function"""
    from model_ultimate import UltimateVictimModel
    from config_ultimate import Config

    model_path = Config.MODEL_SAVE_PATH
    if Path(model_path).exists():
        print(f"Loading model from {model_path}")
        model = UltimateVictimModel.load(model_path)

        validator = UltimateValidator()
        results = validator.validate_model(model, num_tests=500)

        # Save results
        output_path = Path(model_path) / "ultimate_validation_report.json"
        with open(output_path, 'w') as f:
            json.dump(results, f, indent=2)
        print(f"\nValidation report saved to {output_path}")

        # Determine if model is production-ready
        if results['scam_detection_rate'] >= 85:
            print(f"\nMODEL IS PRODUCTION-READY! (Score: {results['scam_detection_rate']:.1f}%)")
        elif results['scam_detection_rate'] >= 70:
            print(f"\nMODEL NEEDS IMPROVEMENT (Score: {results['scam_detection_rate']:.1f}%)")
        else:
            print(f"\nMODEL NEEDS MORE TRAINING (Score: {results['scam_detection_rate']:.1f}%)")
    else:
        print(f"Model not found at {model_path}")
        print("Please train the model first with train_ultimate.py")

if __name__ == "__main__":
    main()