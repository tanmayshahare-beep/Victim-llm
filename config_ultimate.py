# config_ultimate.py
"""ULTIMATE CONFIGURATION - 50+ DATASETS, 20-HOUR TRAINING"""

class Config:
    # ============ MODEL SETTINGS - 1.5B PARAMETERS ============
    MODEL_NAME = "microsoft/DialoGPT-large"  # 1.5B params - ULTIMATE
    MAX_LENGTH = 512
    MAX_NEW_TOKENS = 60

    # ============ ULTIMATE TRAINING SETTINGS ============
    BATCH_SIZE = 4                # 1.5B model needs smaller batch
    GRADIENT_ACCUMULATION = 8     # Effective batch size 32
    LEARNING_RATE = 2e-5
    EPOCHS = 30                  # 20 hours with 1.5B model
    WARMUP_STEPS = 2000
    GRADIENT_CLIP = 1.0
    WEIGHT_DECAY = 0.01
    DROPOUT = 0.1

    # ============ MEGA DATASET TARGETS ============
    TARGET_CONVERSATIONS = 200000  # 200k base conversations
    AUGMENTATION_FACTOR = 50       # 10 MILLION training examples!
    VALIDATION_SPLIT = 0.1        # 1 million validation examples

    # ============ 50+ DATASET SOURCES ============
    USE_UCI = True
    USE_KAGGLE = True
    USE_HUGGINGFACE = True
    USE_GITHUB = True
    USE_ARCHIVE = True
    USE_SPAM_ASSASSIN = True
    USE_ENRON = True
    USE_LING_SPAM = True
    USE_CSDMC = True
    USE_TREG = True
    USE_PU = True
    USE_CEAS = True
    USE_TREC = True
    USE_ECUE = True

    # ============ GENERATION SETTINGS ============
    TEMPERATURE = 0.7
    TOP_K = 50
    TOP_P = 0.92
    REPETITION_PENALTY = 1.15
    NO_REPEAT_NGRAM_SIZE = 3

    # ============ ULTIMATE PATHS ============
    BASE_PATH = "scam_victim_ultimate/"
    RAW_DATA_PATH = BASE_PATH + "datasets/raw/"
    PROCESSED_DATA_PATH = BASE_PATH + "datasets/processed/"
    AUGMENTED_DATA_PATH = BASE_PATH + "datasets/augmented/"
    KAGGLE_PATH = BASE_PATH + "datasets/kaggle/"
    HUGGINGFACE_PATH = BASE_PATH + "datasets/huggingface/"
    MODEL_SAVE_PATH = BASE_PATH + "models/ultimate_model/"
    CHECKPOINT_PATH = BASE_PATH + "models/checkpoints/"
    LOG_PATH = BASE_PATH + "logs/"

    # ============ PERFORMANCE ============
    NUM_WORKERS = 4
    PREFETCH_FACTOR = 2
    PIN_MEMORY = True