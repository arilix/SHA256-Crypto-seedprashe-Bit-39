from bip_utils import Bip39MnemonicGenerator, Bip39SeedGenerator, Bip44, Bip44Coins, Bip39WordsNum, Bip39Languages, Bip44Changes

def generate_bip44_private_key(seed_phrase):
    """
    Generate a private key using BIP-44 standard derivation.

    :param seed_phrase: BIP-39 mnemonic phrase (12 or 24 words).
    :return: Private key in hexadecimal format.
    """
    # Generate seed from the mnemonic phrase
    seed_bytes = Bip39SeedGenerator(seed_phrase).Generate()

    # Derive private key using BIP-44 for Ethereum (m/44'/60'/0'/0/0)
    bip44 = Bip44.FromSeed(seed_bytes, Bip44Coins.ETHEREUM)
    account = bip44.Purpose().Coin().Account(0).Change(Bip44Changes.CHAIN_EXT).AddressIndex(0)

    # Extract the private key in hexadecimal format
    private_key_hex = account.PrivateKey().Raw().ToHex()
    return private_key_hex


if __name__ == "__main__":
    try:
        # Step 1: Pilih entropy strength
        print("Select entropy strength (in bits):")
        print("Options: 128, 160, 192, 224, 256")
        entropy_strength = int(input("Enter the entropy strength in bits: ").strip())

        if entropy_strength not in [128, 160, 192, 224, 256]:
            raise ValueError("Invalid entropy strength. Choose from 128, 160, 192, 224, 256.")

        # Step 2: Pilih jumlah kata (12 atau 24)
        print("\nSelect the number of words for the recovery phrase:")
        print("Options: 12 or 24")
        words_count = int(input("Enter the number of words for the recovery phrase: ").strip())

        if words_count not in [12, 24]:
            raise ValueError("Invalid number of words. Choose either 12 or 24.")

        # Tentukan jumlah kata berdasarkan pilihan pengguna
        words_num = Bip39WordsNum.WORDS_NUM_12 if words_count == 12 else Bip39WordsNum.WORDS_NUM_24

        # Step 3: Generate mnemonic phrase (dengan bahasa Inggris)
        mnemonic_generator = Bip39MnemonicGenerator(Bip39Languages.ENGLISH)
        mnemonic = mnemonic_generator.FromWordsNumber(words_num)
        print("\nGenerated Mnemonic Phrase:")
        print(mnemonic)

        # Step 4: Generate private key
        private_key = generate_bip44_private_key(mnemonic)
        print("\nYour Private Key (BIP-44):")
        print(private_key)

    except ValueError as e:
        print(f"Error: {e}")
    except TypeError as e:
        print(f"Type Error: {e}")
