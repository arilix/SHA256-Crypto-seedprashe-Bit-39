import os
import hashlib
import hmac
import base58
import base64

def load_word_list(file_path):
    """
    Load BIP-39 word list from a file.
    """
    with open(file_path, 'r') as file:
        return [line.strip() for line in file.readlines()]

def generate_entropy(strength):
    """
    Generate random entropy based on the desired strength.
    """
    return os.urandom(strength // 8)

def calculate_checksum(entropy):
    """
    Calculate the checksum of the entropy using SHA-256.
    """
    hash_hex = hashlib.sha256(entropy).hexdigest()
    checksum_length = len(entropy) * 8 // 32
    return bin(int(hash_hex, 16))[2:].zfill(256)[:checksum_length]

def generate_seed_phrase(word_list, strength, num_words):
    """
    Generate a BIP-39 seed phrase.
    """
    entropy = generate_entropy(strength)
    entropy_bits = bin(int.from_bytes(entropy, 'big'))[2:].zfill(len(entropy) * 8)
    checksum_bits = calculate_checksum(entropy)
    combined_bits = entropy_bits + checksum_bits
    words_indices = [int(combined_bits[i:i + 11], 2) for i in range(0, len(combined_bits), 11)]
    seed_phrase = ' '.join([word_list[index] for index in words_indices[:num_words]])
    return seed_phrase

def generate_private_key(seed_phrase, passphrase=""):
    """
    Generate a private key from a BIP-39 seed phrase.
    """
    seed = hashlib.pbkdf2_hmac(
        hash_name="sha512",
        password=seed_phrase.encode("utf-8"),
        salt=("mnemonic" + passphrase).encode("utf-8"),
        iterations=2048,
        dklen=64
    )
    hmac_key = b"Bitcoin seed"
    master_key = hmac.new(hmac_key, seed, hashlib.sha512).digest()
    private_key = master_key[:32]
    return private_key

def convert_private_key(private_key, format_choice):
    """
    Convert private key to the chosen format (Hexadecimal, Base58, Base64).
    """
    if format_choice == "1":
        return private_key.hex()
    elif format_choice == "2":
        return base58.b58encode(private_key).decode()
    elif format_choice == "3":
        return base64.b64encode(private_key).decode()
    else:
        raise ValueError("Invalid format choice. Please choose 1, 2, or 3.")

if __name__ == "__main__":
    file_path = "D:/Coding/BIP-39 word/bip39_word.txt"  # Update file path
    try:
        # Load the BIP-39 word list
        bip39_word_list = load_word_list(file_path)
        
        # Ask the user for the entropy strength
        strength = int(input("Enter the entropy strength in bits (128, 160, 192, 224, 256): "))
        if strength not in [128, 160, 192, 224, 256]:
            raise ValueError("Entropy strength must be one of [128, 160, 192, 224, 256].")
        
        # Ask the user for the number of words in the recovery phrase
        num_words = int(input("Enter the number of words for the recovery phrase (12 or 24): "))
        if num_words not in [12, 24]:
            raise ValueError("Number of words must be 12 or 24.")
        
        # Generate the seed phrase
        seed_phrase = generate_seed_phrase(bip39_word_list, strength, num_words)
        print("\nYour Recovery Phrase:")
        print(seed_phrase)
        
        # Generate the private key from the seed phrase
        private_key_bytes = generate_private_key(seed_phrase)
        
        # Display the raw private key in byte format and hexadecimal
        print("\nRaw Private Key (Bytes):")
        print(private_key_bytes)
        print("\nRaw Private Key (Hexadecimal):")
        print(private_key_bytes.hex())
        
        # Ask the user for the desired output format
        print("\nChoose the output format for the Private Key:")
        print("1. Hexadecimal")
        print("2. Base58")
        print("3. Base64")
        format_choice = input("Enter your choice (1/2/3): ").strip()
        
        # Convert and display the private key in the chosen format
        private_key_formatted = convert_private_key(private_key_bytes, format_choice)
        print(f"\nYour Private Key ({format_choice}):")
        print(private_key_formatted)
    
    except FileNotFoundError:
        print(f"Error: The file '{file_path}' was not found. Please check the file name and path.")
    except ValueError as e:
        print(f"Error: {e}")
