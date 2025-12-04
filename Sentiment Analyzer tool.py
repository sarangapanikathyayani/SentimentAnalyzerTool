import string

# The knowledge base (Lexicon) for sentiment analysis
POSITIVE_WORDS = ['amazing', 'love', 'great', 'happy', 'success', 'wonderful', 'excellent', 'fantastic', 'best', 'good', 'joy']
NEGATIVE_WORDS = ['bad', 'awful', 'terrible', 'hate', 'fail', 'disappointed', 'poor', 'worst', 'sad', 'angry', 'no']

# Helper to easily remove punctuation later
PUNCTUATION_TO_REMOVE = str.maketrans('', '', string.punctuation)







def read_file_content(filepath):
    """Reads the content of the file safely, handling FileNotFoundError."""
    try:
        # Use 'with open' to ensure the file is closed automatically
        with open(filepath, 'r', encoding='utf-8') as f:
            content = f.read()
        return content
    except FileNotFoundError:
        print(f"\n❌ ERROR: File not found at path: {filepath}")
        return None
    except Exception as e:
        print(f"\n❌ ERROR reading file: {e}")
        return None

def clean_text(text):
    """Converts text to lowercase, removes punctuation, and splits into a word list."""
    
    # 1. Lowercase
    cleaned = text.lower()
    
    # 2. Remove Punctuation
    # The translate method is very efficient for bulk replacement
    cleaned = cleaned.translate(PUNCTUATION_TO_REMOVE)
    
    # 3. Tokenize (Split into a list of words)
    word_list = cleaned.split()
def analyze_sentiment(word_list):
    """Calculates the total sentiment score based on positive and negative keywords."""
    score = 0
    
    for word in word_list:
        if word in POSITIVE_WORDS:
            score += 1  # Rule 1: Increase score for positive words
        elif word in NEGATIVE_WORDS:
            score -= 1  # Rule 2: Decrease score for negative words
            
    return score
def process_file(filepath):
    """Handles the full workflow: read, clean, score, and report."""
    
    # --- Step 1: Read the file ---
    raw_content = read_file_content(filepath)
    if raw_content is None:
        return # Stop if file reading failed
    
    # --- Step 2: Clean the text ---
    word_list = clean_text(raw_content)
    
    # --- Step 3: Analyze the score ---
    final_score = analyze_sentiment(word_list)
    
    # --- Step 4: Classify and Report ---
    
    print("\n--- Sentiment Analysis Report ---")
    print(f"File Processed: {filepath}")
    print(f"Total Words Analyzed: {len(word_list)}")
    print(f"Calculated Score: {final_score}")
    
    # Classification Logic
    if final_score > 0:
        sentiment = "POSITIVE 😊"
    elif final_score < 0:
        sentiment = "NEGATIVE 😠"
    else:
        sentiment = "NEUTRAL 😐"
    
    print(f"FINAL SENTIMENT: {sentiment}")
    print("---------------------------------")
    
    # 

def run_cli():
    """The main command-line interface loop for the tool."""
    
    print("--- Rule-Based Sentiment Analyzer Tool ---")
    
    while True:
        print("\n--- MENU ---")
        print(" [1] Analyze a Text File")
        print(" [2] Exit")
        print("------------")
        
        choice = input("Enter your choice (1 or 2): ").strip()
        
        if choice == '1':
            filepath = input("Enter the path to the text file: ").strip()
            process_file(filepath)
            
        elif choice == '2':
            print("\n👋 Thank you for using the tool. Goodbye!")
            break
            
        else:
            print("\n❌ Invalid choice. Please enter 1 or 2.")

# --- Start the program ---
if __name__ == "__main__":
    run_cli()

