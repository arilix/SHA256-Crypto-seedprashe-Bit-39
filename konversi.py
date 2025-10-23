import base58
import base64

def convert_private_key():
    # Masukkan kunci privat dalam hexadecimal dari terminal
    private_key_hex = input("Enter your private key in hexadecimal format: ").strip()

    try:
        # Ubah kunci privat dari hex ke bytes
        private_key_bytes = bytes.fromhex(private_key_hex)
    except ValueError:
        print("Invalid hexadecimal format. Please try again.")
        return

    # Pilih format output
    print("\nChoose the output format:")
    print("1. Hexadecimal")
    print("2. Base58")
    print("3. Base64")
    format_choice = input("Enter your choice (1/2/3): ").strip()

    if format_choice == "1":
        # Tetap dalam format Hexadecimal
        print(f"\nPrivate Key in Hexadecimal format:\n{private_key_hex}")

    elif format_choice == "2":
        # Konversi ke Base58
        private_key_base58 = base58.b58encode(private_key_bytes).decode()
        print(f"\nPrivate Key in Base58 format:\n{private_key_base58}")

    elif format_choice == "3":
        # Konversi ke Base64
        private_key_base64 = base64.b64encode(private_key_bytes).decode()
        print(f"\nPrivate Key in Base64 format:\n{private_key_base64}")

    else:
        print("Invalid choice. Please select 1, 2, or 3.")

if __name__ == "__main__":
    convert_private_key()
