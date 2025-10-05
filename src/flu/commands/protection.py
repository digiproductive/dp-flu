import os


def prompt_user_for_protection() -> None:
    """
    Prompt the user to set up Flu protection by adding a safe alias
    that intercepts Flutter CLI commands and prevents accidental upgrades.

    This helps ensure Flu manages the Flutter versions safely.

    Raises:
        None
    """
    # Step 1: Inform the user about protection
    print(
        "\n🔒[bold yellow]Flu can protect your Flutter SDK from accidental upgrades.[/bold yellow]"
    )

    choice = input("Would you like to set up protection now? (Y/n): ").strip().lower()

    if choice in ["n", "no"]:
        # Step 2: Respect user's decision to skip
        print(
            "👍 No changes made. You can set up protection manually later if desired."
        )
        return

    # Step 3: Attempt to detect user's shell config file
    home = os.path.expanduser("~")
    shell_configs = [".zshrc", ".bashrc", ".bash_profile"]
    shell_config_path = None

    for config in shell_configs:
        possible_path = os.path.join(home, config)
        if os.path.exists(possible_path):
            shell_config_path = possible_path
            break

    # Step 4: If no config file found, instruct manual setup
    if not shell_config_path:
        print(
            "\n⚠️ [yellow]Could not find your shell configuration file automatically.[/yellow]"
        )
        print("Please manually add the following line to your shell startup file:\n")
        print('    alias flutter="flu flutter"\n')
        return

    # Step 5: Append alias to the shell config
    alias_line = '\n# Added by Flu\nalias flutter="flu flutter"\n'
    try:
        with open(shell_config_path, "a") as f:
            f.write(alias_line)

        # Step 6: Notify user
        print(f"\n✅ Added Flutter protection alias to {shell_config_path}")
        print(
            f"🔄 Please restart your terminal or run `source {shell_config_path}` to apply the changes."
        )
    except Exception as e:
        print(f"❌ [red]Failed to update {shell_config_path}:[/] {e}")
