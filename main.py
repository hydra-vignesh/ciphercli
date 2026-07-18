from rich.console import Console
from banner import show_banner
from menu import show_main_menu, show_encode_menu, show_decode_menu
from utils import success, error, info

from crypto_encodings import (
    base64_codec,
    hex_codec,
    base32_codec,
    base85_codec,
    base65536_codec,
)
from ciphers import rot, caesar, vigenere
from hashers import md5_hash, sha256_hash

console = Console()

def main():
    show_banner()

    while True:
        show_main_menu()
        choice = console.input("[bold green]➜ Select option:[/bold green] ")

        # ================= ENCODE =================
        if choice == "1":
            show_encode_menu()
            c = console.input("[bold green]➜ Select encoding:[/bold green] ")
            text = console.input("[bold green]➜ Enter text:[/bold green] ")

            try:
                if c == "1":
                    success("Base64 Encode", base64_codec.encode(text))

                elif c == "2":
                    success("Hex Encode", hex_codec.encode(text))

                elif c == "3":
                    success("Base32 Encode", base32_codec.encode(text))

                elif c == "4":
                    success("Base85 Encode", base85_codec.encode(text))

                elif c == "5":
                    success(
                        "Base65536 Encode",
                        base65536_codec.encode(text) +
                        "\n\n[italic]Unicode output is expected[/italic]"
                    )

                elif c == "6":
                    success("ROT13 Encode", rot.rot13(text))

                elif c == "7":
                    success("ROT47 Encode", rot.rot47(text))

                elif c == "8":
                    shift = int(console.input("[bold green]➜ Enter shift:[/bold green] "))
                    success("Caesar Encode", caesar.encrypt(text, shift))

                elif c == "9":
                    key = console.input("[bold green]➜ Enter key:[/bold green] ")
                    success("Vigenère Encode", vigenere.encrypt(text, key))

                elif c == "0":
                    continue

                else:
                    error("Invalid Option", "Please select a valid encoding")

            except Exception as e:
                error("Encoding Error", str(e))

            console.print()

        # ================= DECODE =================
        elif choice == "2":
            show_decode_menu()
            c = console.input("[bold green]➜ Select decoding:[/bold green] ")
            text = console.input("[bold green]➜ Enter text:[/bold green] ")

            try:
                if c == "1":
                    success("Base64 Decode", base64_codec.decode(text))

                elif c == "2":
                    success("Hex Decode", hex_codec.decode(text))

                elif c == "3":
                    success("Base32 Decode", base32_codec.decode(text))

                elif c == "4":
                    success("Base85 Decode", base85_codec.decode(text))

                elif c == "5":
                    success("Base65536 Decode", base65536_codec.decode(text))

                elif c == "6":
                    success("ROT13 Decode", rot.rot13(text))

                elif c == "7":
                    success("ROT47 Decode", rot.rot47(text))

                elif c == "8":
                    shift = int(console.input("[bold green]➜ Enter shift:[/bold green] "))
                    success("Caesar Decode", caesar.decrypt(text, shift))

                elif c == "9":
                    key = console.input("[bold green]➜ Enter key:[/bold green] ")
                    success("Vigenère Decode", vigenere.decrypt(text, key))

                elif c == "0":
                    continue

                else:
                    error("Invalid Option", "Please select a valid decoding")

            except Exception as e:
                error("Decoding Error", str(e))

            console.print()

        # ================= HASH =================
        elif choice == "3":
            text = console.input("[bold green]➜ Enter text:[/bold green] ")

            hash_output = (
                f"[bold]MD5[/bold]\n{md5_hash.generate(text)}\n\n"
                f"[bold]SHA-256[/bold]\n{sha256_hash.generate(text)}"
            )

            success("Hash Result", hash_output)
            console.print()

        # ================= EXIT =================
        elif choice == "0":
            info("Exit", "Goodbye 👋")
            break

        else:
            error("Invalid Option", "Please select a valid menu option")
            console.print()


if __name__ == "__main__":
    main()
