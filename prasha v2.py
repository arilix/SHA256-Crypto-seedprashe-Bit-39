import os
import hashlib

def load_word_list(file_path):
    """
    Load BIP-39 word list from a file.
    
    :param file_path: Path to the file containing the BIP-39 words.
    :return: List of words.
    """
    with open(file_path, 'r') as file:
        return [line.strip() for line in file.readlines()]

def generate_entropy(num_words):
    """
    Generate random entropy based on the desired number of words.
    
    :param num_words: Number of words in the recovery phrase (12 or 24).
    :return: Random entropy as a byte string.
    """
    if num_words == 12:
        strength = 128  # 128 bits for 12 words
    elif num_words == 24:
        strength = 256  # 256 bits for 24 words
    else:
        raise ValueError("Number of words must be 12 or 24.")
    return os.urandom(strength // 8)

def calculate_checksum(entropy):
    """
    Calculate the checksum of the entropy using SHA-256.
    
    :param entropy: Byte string of entropy.
    :return: Checksum bits as a string.
    """
    hash_hex = hashlib.sha256(entropy).hexdigest()
    checksum_length = len(entropy) * 8 // 32
    return bin(int(hash_hex, 16))[2:].zfill(256)[:checksum_length]

def generate_seed_phrase(word_list, num_words):
    """
    Generate a BIP-39 seed phrase.
    
    :param word_list: List of BIP-39 words.
    :param num_words: Number of words in the recovery phrase (12 or 24).
    :return: Seed phrase as a string.
    """
    # Step 1: Generate entropy
    entropy = generate_entropy(num_words)
    
    # Step 2: Calculate checksum and append it to entropy
    entropy_bits = bin(int.from_bytes(entropy, 'big'))[2:].zfill(len(entropy) * 8)
    checksum_bits = calculate_checksum(entropy)
    combined_bits = entropy_bits + checksum_bits

    # Step 3: Split combined bits into 11-bit segments
    words_indices = [int(combined_bits[i:i + 11], 2) for i in range(0, len(combined_bits), 11)]

    # Step 4: Map indices to word list
    seed_phrase = ' '.join([word_list[index] for index in words_indices])

    return seed_phrase

if __name__ == "__main__":
    # Update the file path to match your file's location and name
    file_path = "D:/Coding/BIP-39 word/bip39_word.txt"  # Use the correct path
    
    try:
        # Load the BIP-39 word list from the file
        bip39_word_list = load_word_list(file_path)
        
        # Ask the user for the number of words in the recovery phrase
        num_words = int(input("Enter the number of words for the recovery phrase (12 or 24): "))
        
        # Generate and display the seed phrase
        seed_phrase = generate_seed_phrase(bip39_word_list, num_words)
        print("\nYour Recovery Phrase:")
        print(seed_phrase)
    except FileNotFoundError:
        print(f"Error: The file '{file_path}' was not found. Please check the file name and path.")
    except ValueError as e:
        print(f"Error: {e}")
