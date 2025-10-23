from bip_utils import Bip39SeedGenerator, Bip44, Bip44Coins, Bip44Changes
from itertools import permutations


def generate_private_key_from_mnemonic(mnemonic_phrase):
    """
    Generate a private key from a given mnemonic phrase using BIP-44 standard derivation.

    :param mnemonic_phrase: Mnemonic phrase (12 or 24 words).
    :return: Private key in hexadecimal format.
    """
    seed_bytes = Bip39SeedGenerator(mnemonic_phrase).Generate()
    bip44 = Bip44.FromSeed(seed_bytes, Bip44Coins.ETHEREUM)
    account = bip44.Purpose().Coin().Account(0).Change(Bip44Changes.CHAIN_EXT).AddressIndex(0)
    return account.PrivateKey().Raw().ToHex()


def brute_force_mnemonic(target_private_key, word_list):
    """
    Attempt to recover the mnemonic phrase by brute-forcing combinations of words.

    :param target_private_key: The target private key to match.
    :param word_list: List of possible words for the mnemonic phrase.
    :return: The recovered mnemonic phrase if found, None otherwise.
    """
    print("Starting brute force...")
    for mnemonic in permutations(word_list, 12):  # Assuming 12-word mnemonic
        try:
            mnemonic_phrase = " ".join(mnemonic)
            private_key = generate_private_key_from_mnemonic(mnemonic_phrase)
            if private_key == target_private_key:
                return mnemonic_phrase
        except Exception:
            continue
    return None


def load_wordlist_from_file(file_path):
    """
    Load the BIP-39 wordlist from a file.

    :param file_path: Path to the file containing the BIP-39 wordlist.
    :return: List of words from the file.
    """
    try:
        with open(file_path, 'r') as file:
            return [line.strip() for line in file if line.strip()]
    except FileNotFoundError:
        raise FileNotFoundError(f"Wordlist file not found at: {file_path}")


if __name__ == "__main__":
    try:
        # Input target private key
        target_private_key = input("Enter your target Private Key (BIP-44): ").strip()

        # Use a fixed path for the wordlist file
        file_path = "D:/Coding/BIP-39 word/bip39_word.txt"
        print(f"\nLoading wordlist from: {file_path}")

        # Load BIP-39 wordlist from the specified file
        word_list = load_wordlist_from_file(file_path)

        # Brute force to recover mnemonic phrase
        print("\nAttempting to recover mnemonic phrase. This might take a long time...")
        mnemonic_phrase = brute_force_mnemonic(target_private_key, word_list)

        if mnemonic_phrase:
            print("\nRecovered Mnemonic Phrase:")
            print(mnemonic_phrase)
        else:
            print("\nMnemonic phrase could not be recovered.")
    except FileNotFoundError as e:
        print(f"Error: {e}")
    except Exception as e:
        print(f"Error: {e}")