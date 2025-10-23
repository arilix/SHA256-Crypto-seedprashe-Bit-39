from bip_utils import Bip39SeedGenerator, Bip44, Bip44Coins, Bip44Changes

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
        # Input the mnemonic phrase
        mnemonic_phrase = input("Enter your Mnemonic Phrase: ").strip()

        # Generate private key from the mnemonic phrase
        private_key = generate_bip44_private_key(mnemonic_phrase)
        print("\nDerived Private Key (BIP-44):")
        print(private_key)

    except Exception as e:
        print(f"Error: {e}")
