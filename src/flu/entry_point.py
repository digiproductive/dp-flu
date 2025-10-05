import sys
from rich.console import Console
from flu.console_design.banners import show_flu_welcome_once

console = Console()


def entry_point() -> None:
    """
    Main CLI entrypoint that dispatches commands based on provided arguments.

    This function parses the command-line arguments and dynamically imports
    and invokes the appropriate command handlers.
    """

    # Step 1: Show Flu welcome screen (only once)
    show_flu_welcome_once()

    # Step 2: Parse CLI arguments and remove the script name in position 0
    args: list[str] = sys.argv[1:]

    # Step 3: Dispatch based on command
    match args:
        case []:
            console.print("[bold red]Usage:[/] flu <command>")

        case ["install", *rest]:
            from flu.commands.install import InstallCommand

            InstallCommand()(rest)

        case ["clean-install", *rest]:
            from flu.commands.clean_uninstall import CleanInstallCommand

            CleanInstallCommand()(rest)

        case ["cleanup", *rest]:
            from flu.commands.cleanup import CleanupCommand

            CleanupCommand()(rest)

        case ["doctor"]:
            from flu.commands.doctor import DoctorCommand

            DoctorCommand()()

        case ["repair", *rest]:
            from flu.commands.repair import RepairCommand

            RepairCommand()(rest)

        case ["unprotect"]:
            from flu.commands.unprotect import UnprotectCommand

            UnprotectCommand()()

        case ["help"]:
            from flu.commands.help import HelpCommand

            HelpCommand()()

        case ["use", *rest]:
            from flu.commands.use import UseCommand

            UseCommand()(rest)

        case ["local"]:
            from flu.commands.local_sdk import LocalSdkCommand

            LocalSdkCommand()()

        case ["list", *rest]:
            from flu.commands.list_ import ListCommand

            ListCommand()(rest)

        case ["remove", *rest]:
            from flu.commands.remove import RemoveCommand

            RemoveCommand()(rest)

        case ["current"]:
            from flu.commands.current_sdk import CurrentSdkCommand

            CurrentSdkCommand()()

        case ["flutter", *rest]:
            from flu.commands.flutter_proxy import FlutterProxyCommand

            FlutterProxyCommand()(["flutter"] + rest)

        case _:
            console.print(
                "\n[bold yellow]🤔 Either I'm dumb or this flu command doesn't exist.[/bold yellow]"
            )
            console.print("[bold green]🚀 Run: `flu help` for the truth.[/bold green]")
