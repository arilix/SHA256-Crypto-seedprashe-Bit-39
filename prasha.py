import os
import hashlib

def load_word_list(file_path):
    """
    Load BIP-39 word list from a file.
    
    :param file_path: Path to the file containing the BIP-39 words
    :return: List of words
    """
    with open(file_path, 'r') as file:
        return [line.strip() for line in file.readlines()]

def generate_entropy(strength=128):
    """
    Generate random entropy based on the desired strength.
    
    :param strength: Entropy strength in bits (128, 160, 192, 224, 256).
    :return: Random entropy as a byte string.
    """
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

def generate_seed_phrase(word_list, strength=128):
    """
    Generate a BIP-39 seed phrase.
    
    :param word_list: List of BIP-39 words.
    :param strength: Entropy strength in bits (128, 160, 192, 224, 256).
    :return: Seed phrase as a string.
    """
    # Step 1: Generate entropy
    entropy = generate_entropy(strength)
    
    # Step 2: Calculate checksum and append it to entropy
    entropy_bits = bin(int.from_bytes(entropy, 'big'))[2:].zfill(strength)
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
        
        # Ask the user for the entropy strength
        strength_input = int(input("Enter the entropy strength in bits (128, 160, 192, 224, 256): "))
        if strength_input not in [128, 160, 192, 224, 256]:
            raise ValueError("Entropy strength must be one of [128, 160, 192, 224, 256].")
        
        # Generate and display the seed phrase
        seed_phrase = generate_seed_phrase(bip39_word_list, strength_input)
        print("\nYour Seed Phrase:")
        print(seed_phrase)
    except FileNotFoundError:
        print(f"Error: The file '{file_path}' was not found. Please check the file name and path.")
    except ValueError as e:
        print(f"Error: {e}")
