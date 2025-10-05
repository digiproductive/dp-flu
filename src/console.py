# src/flu/console.py

from rich.console import Console
from rich.progress import Progress

console = Console()


def info(message):
    console.print(f"[cyan][INFO][/cyan] {message}")


def success(message):
    console.print(f"[green]✅ {message}[/green]")


def warn(message):
    console.print(f"[yellow]⚠️  {message}[/yellow]")


def error(message):
    console.print(f"[bold red]❌ {message}[/bold red]")


def headline(message):
    console.print(f"\n[bold blue]{message}[/bold blue]")


def section(title):
    console.rule(f"[bold magenta]{title}")


def get_progress():
    return Progress(console=console)
