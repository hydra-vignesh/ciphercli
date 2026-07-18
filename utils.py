from rich.console import Console
from rich.panel import Panel
from rich.text import Text
from rich.align import Align

console = Console()


def success(title: str, message: str):
    """
    Green success panel for outputs
    """
    panel = Panel(
        Align.left(Text(message, style="bold green")),
        title=f"[bold green]{title}[/bold green]",
        border_style="green",
        padding=(1, 4),
        expand=True,
    )
    console.print(panel)


def error(title: str, message: str):
    """
    Red error panel
    """
    panel = Panel(
        Align.left(Text(message, style="bold red")),
        title=f"[bold red]{title}[/bold red]",
        border_style="red",
        padding=(1, 4),
        expand=True,
    )
    console.print(panel)


def info(title: str, message: str):
    """
    Blue/cyan info panel
    """
    panel = Panel(
        Align.left(Text(message, style="cyan")),
        title=f"[bold cyan]{title}[/bold cyan]",
        border_style="cyan",
        padding=(1, 4),
        expand=True,
    )
    console.print(panel)
