import os
from rich.console import Console

console = Console()


class UnprotectCommand:
    """
    Command to remove the Flu alias from the user's shell configuration.

    This safely deletes the `alias flutter="flu flutter"` line from typical shell config files.
    """

    def __init__(self) -> None:
        self.possible_configs = [".zshrc", ".bashrc", ".bash_profile"]
        self.alias_line = 'alias flutter="flu flutter"'

    def __call__(self) -> None:
        """
        Execute the unprotect command.

        Args:
            args (list[str], optional): CLI arguments (not used).
        """
        console.print("\n🛡️ [bold green]Running Flu Unprotect...[/bold green]\n")
        home = os.path.expanduser("~")
        removed = False

        for config in self.possible_configs:
            config_path = os.path.join(home, config)
            if os.path.exists(config_path):
                with open(config_path, "r") as f:
                    lines = f.readlines()

                new_lines = [line for line in lines if self.alias_line not in line]

                if len(new_lines) != len(lines):
                    with open(config_path, "w") as f:
                        f.writelines(new_lines)

                    removed = True
                    console.print(
                        f"[green]✅ Removed Flu alias from {config_path}[/green]"
                    )
                    break

        if not removed:
            console.print(
                "[yellow]⚠️ No Flu alias found in your shell configs.[/yellow]"
            )

        console.print("\n[bold green]✅ Flu unprotect finished![/bold green]")
