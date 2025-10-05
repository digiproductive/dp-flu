
| Command               | Description                                          |
|-----------------------|------------------------------------------------------|
| `install <ver>`        | Download a specific Flutter version                  |
| `install latest`       | Install latest version from a channel                |
| `use <ver>`            | Use a Flutter version globally                       |
| `use <ver> --local`    | Use Flutter version for just this project            |
| `list`                 | List installed versions                              |
| `remove <ver>`         | Uninstall a version                                  |
| `current`              | Show global/local linked version                     |
| `doctor`               | Check your setup, Flutter version sync, and protection|
| `repair`               | Reinstall the expected Flutter version if corrupted  |
| `unprotect`            | Remove Flu's Flutter protection alias safely         |
| `welcome`              | Show the welcome splash again                        |
| `clean-install`        | Remove all versions and links (does not uninstall CLI)|
| `flutter <cmd>`        | Proxy to real Flutter CLI (blocks upgrade if protected)|
---

🧪 **Example Usage**

```bash
flu install 3.19.0
flu install latest stable
flu use 3.19.0
flu use 3.19.0 --local
flu remove 3.10.1
flu current
flu doctor
flu repair
flu unprotect
flu flutter pub get
flu flutter upgrade   # (will be blocked nicely if protected)