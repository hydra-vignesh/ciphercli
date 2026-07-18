from rich.console import Console
from rich.panel import Panel

console = Console()

def show_main_menu():
    console.print(Panel("""
[1] Encode Text
[2] Decode Text
[3] Hash Text
[0] Exit
""", title="MAIN MENU", border_style="green"))

def show_encode_menu():
    console.print(Panel("""
[1] Base64
[2] Hex
[3] Base32
[4] Base85
[5] Base65536
[6] ROT13
[7] ROT47
[8] Caesar
[9] Vigenere
[0] Back
""", title="ENCODE MENU", border_style="green"))

def show_decode_menu():
    console.print(Panel("""
[1] Base64
[2] Hex
[3] Base32
[4] Base85
[5] Base65536
[6] ROT13
[7] ROT47
[8] Caesar
[9] Vigenere
[0] Back
""", title="DECODE MENU", border_style="green"))
