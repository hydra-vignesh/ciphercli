from rich.console import Console
from rich.text import Text
import pyfiglet

console = Console()

def show_banner():
    ascii_banner = pyfiglet.figlet_format("CIPHER CLI", font="slant")
    banner_text = Text(ascii_banner, style="bold green")
    console.print(banner_text)

    console.print("[green]Terminal Cipher Toolkit[/green]")
    console.print("[green]Developed by: HydraRoot[/green]")
    console.print("[green]Version: 1.0[/green]\n")
