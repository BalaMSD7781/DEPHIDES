import os
import sys
import warnings
import logging
import time
from urllib.parse import urlparse
import pickle
import numpy as np

os.environ['TF_CPP_MIN_LOG_LEVEL'] = '3'
os.environ['TF_ENABLE_ONEDNN_OPTS'] = '0'
warnings.filterwarnings("ignore")

import tensorflow.keras.preprocessing.text
sys.modules['keras.preprocessing.text'] = tensorflow.keras.preprocessing.text

import tensorflow as tf
from tensorflow.keras.preprocessing.sequence import pad_sequences
import absl.logging

absl.logging.set_verbosity(absl.logging.ERROR)
tf.get_logger().setLevel('ERROR')
logging.getLogger('tensorflow').setLevel(logging.ERROR)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
MODEL_PATH = os.path.join(BASE_DIR, '..', 'test_results', 'cnn_bilstm', 'best_model.h5')
TOKENIZER_PATH = os.path.join(BASE_DIR, 'tokenizer.pkl')

TRUSTED_DOMAINS = {
    "google.com", "gemini.google.com", "chatgpt.com", "openai.com", "claude.ai", 
    "github.com", "aws.amazon.com", "azure.microsoft.com", "apple.com", "microsoft.com", 
    "youtube.com", "linkedin.com", "onlinesbi.sbi", "hdfcbank.com", "mitindia.edu", "annauniv.edu"
}

def is_trusted_heuristic(url):
    try:
        domain = urlparse(url).netloc.lower()
        if domain.startswith("www."):
            domain = domain[4:]
        if domain in TRUSTED_DOMAINS or domain.endswith((".edu", ".gov", ".ac.in")):
            return True
        return False
    except:
        return False

def load_system():
    if not os.path.exists(MODEL_PATH):
        print(f"\n[X] ERROR: Model not found at {MODEL_PATH}")
        sys.exit(1)
    if not os.path.exists(TOKENIZER_PATH):
        print(f"\n[X] ERROR: Tokenizer not found at {TOKENIZER_PATH}")
        sys.exit(1)
        
    model = tf.keras.models.load_model(MODEL_PATH)
    with open(TOKENIZER_PATH, 'rb') as f:
        tokenizer = pickle.load(f)
    return model, tokenizer

def main():
    os.system('cls' if os.name == 'nt' else 'clear')
    print("="*60)
    print(" 🛡️ DEPHIDES: Deep Learning Phishing Detection System")
    print("="*60)
    
    print("\n[*] Initializing CNN+BiLSTM Architecture...")
    model, tokenizer = load_system()
    categories = ['phishing', 'legitimate']
    print("[+] Core systems online and ready.\n")
    
    while True:
        try:
            url_input = input("Enter URL to scan (or 'exit' to quit) > ").strip()
            
            if url_input.lower() == 'exit':
                print("\nShutting down DEPHIDES. Stay safe!\n")
                break
            if not url_input:
                continue
                
            print("\n[*] Scanning URL structure...")
            time.sleep(0.5) 
            
            # Heuristic Check
            if is_trusted_heuristic(url_input):
                print("-" * 40)
                print(f" TARGET     : {url_input}")
                print(" ENGINE     : Heuristic Allowlist")
                print(" PREDICTION : ✅ LEGITIMATE")
                print(" CONFIDENCE : 100.00%")
                print("-" * 40 + "\n")
                continue
                
            # Deep Learning Check 
            url_lower = url_input.lower()
            seq = tokenizer.texts_to_sequences([url_lower])
            padded_seq = pad_sequences(seq, maxlen=200)
            
            probabilities = model.predict(padded_seq, verbose=0)[0]
            prediction_index = np.argmax(probabilities)
            
            result = categories[prediction_index]
            confidence = probabilities[prediction_index] * 100
            
            status_display = "🚨 PHISHING" if result == 'phishing' else "✅ LEGITIMATE"
            
            print("-" * 40)
            print(f" TARGET     : {url_input}")
            print(" ENGINE     : CNN + BiLSTM")
            print(f" PREDICTION : {status_display}")
            print(f" CONFIDENCE : {confidence:.2f}%")
            print("-" * 40 + "\n")
            
        except KeyboardInterrupt:
            print("\n\nShutting down DEPHIDES. Stay safe!\n")
            break

if __name__ == "__main__":
    main()