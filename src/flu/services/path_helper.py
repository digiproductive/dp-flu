import os

def detect_shell() -> str | None:
    """
    Detect the user's shell configuration file based on the SHELL environment variable.

    Returns:
        str | None: The name of the shell profile file (e.g., '.zshrc') or None if unknown.
    """
    shell = os.environ.get('SHELL', '')
    if 'zsh' in shell:
        return '.zshrc'
    if 'bash' in shell:
        return '.bashrc'
    return None

def ensure_flutter_in_path() -> None:
    """
    Ensure that the user's shell profile includes the Flutter 'bin' directory in the PATH.

    - If already configured, does nothing.
    - If missing, prompts the user to add the necessary export line.
    """
    # Step 1: Detect the user's shell profile
    shell_profile = detect_shell()
    home = os.path.expanduser('~')
    
    if not shell_profile:
        print("⚠️ Could not detect your shell automatically.")
        print('Please manually add: export PATH="$HOME/flutter/bin:$PATH"')
        return

    profile_path = os.path.join(home, shell_profile)

    # Step 2: Check if Flutter bin already in PATH
    if os.path.exists(profile_path):
        with open(profile_path, 'r') as f:
            content = f.read()
            if 'flutter/bin' in content:
                print("✅ Flutter bin already configured in your PATH.")
                return

    # Step 3: Prompt user for confirmation
    try:
        confirm = input(f"❓ Would you like to add Flutter to your {shell_profile}? [Y/n]: ").lower()
    except EOFError:
        confirm = 'n'

    # Step 4: Update the shell profile if user agrees
    if confirm in ('', 'y', 'yes'):
        with open(profile_path, 'a') as f:
            f.write('\n# Added by Flu\nexport PATH="$HOME/flutter/bin:$PATH"\n')
        print(f"✅ Flutter bin path added to {profile_path}")
        print(f"💡 Please run: source ~/{shell_profile} or restart your terminal.")
    else:
        print('💡 Please manually add: export PATH="$HOME/flutter/bin:$PATH" to your shell profile manually.')