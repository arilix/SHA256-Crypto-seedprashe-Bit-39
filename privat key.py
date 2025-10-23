import hashlib
import hmac
from mnemonic import Mnemonic

def generate_private_key_from_seed(seed_phrase, passphrase=""):
    """
    Generate a private key from a BIP-39 seed phrase.

    :param seed_phrase: 12 or 24-word BIP-39 seed phrase.
    :param passphrase: Optional passphrase for added security.
    :return: Private key in hexadecimal format.
    """
    # Step 1: Generate seed from mnemonic (BIP-39 standard)
    mnemo = Mnemonic("english")
    seed = mnemo.to_seed(seed_phrase, passphrase)

    # Step 2: Generate master private key using HMAC-SHA512
    hmac_key = b"Bitcoin seed"
    master_key = hmac.new(hmac_key, seed, hashlib.sha512).digest()

    # Step 3: Extract private key (first 32 bytes of master key)
    private_key = master_key[:32]

    return private_key.hex()


if __name__ == "__main__":
    # Example seed phrase (replace with your 12 or 24-word phrase)
    seed_phrase = input("Enter your BIP-39 seed phrase: ").strip()

    # Optional: Add passphrase for extra security (optional in most wallets)
    passphrase = input("Enter your passphrase (leave empty for none): ").strip()

    # Generate private key
    private_key = generate_private_key_from_seed(seed_phrase, passphrase)
    print(f"\nYour Private Key: {private_key}")
