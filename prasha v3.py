import random

def load_word_list(file_path):
    """
    Load BIP-39 word list from a file.
    
    :param file_path: Path to the file containing the BIP-39 words
    :return: List of words
    """
    with open(file_path, 'r') as file:
        return [line.strip() for line in file.readlines()]

def generate_recovery_phrase(word_list, num_words=12):
    """
    Generate a recovery phrase from a BIP-39 word list.
    
    :param word_list: List of BIP-39 words
    :param num_words: Number of words in the recovery phrase (12 or 24)
    :return: List of randomly selected words
    """
    if num_words not in [12, 24]:
        raise ValueError("Recovery phrase must be 12 or 24 words long.")
    
    return random.sample(word_list, num_words)

if __name__ == "__main__":
    # Update the file path to match your file's location and name
    file_path = "D:/Coding/BIP-39 word/bip39_word.txt"  # Use the correct path
    
    try:
        # Load the BIP-39 word list from the file
        bip39_word_list = load_word_list(file_path)
        
        # Ask the user for the number of words in the recovery phrase
        num_words = int(input("Enter the number of words for the recovery phrase (12 or 24): "))
        
        # Generate and display the recovery phrase
        recovery_phrase = generate_recovery_phrase(bip39_word_list, num_words)
        print("\nYour Recovery Phrase:")
        print(" ".join(recovery_phrase))
    except FileNotFoundError:
        print(f"Error: The file '{file_path}' was not found. Please check the file name and path.")
    except ValueError as e:
        print(f"Error: {e}")