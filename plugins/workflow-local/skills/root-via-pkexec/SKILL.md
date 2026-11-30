---
name: root-via-pkexec
description: Use whenever a task needs root or elevated permissions — sudo, "Permission denied" on a system file or device (/dev/tty*, /etc, /sys, /usr), adding a user to a group, systemctl, pacman, udev rules, setfacl/chmod/chown on system paths, mounting, fixing corrupted system files. Run the command yourself with pkexec so the Polkit agent asks the user for the password graphically; never use sudo and never ask the user to run `! sudo ...`.
---

# Root via pkexec

On this machine `sudo` has no TTY/askpass and fails. The Polkit agent is set up and works: `pkexec` shows a graphical password prompt, the user types the password there, and you keep working without stopping.

## Rules

1. Need root → run it yourself: `pkexec <cmd>` or `pkexec bash -c '<cmd1> && <cmd2>'`.
2. Never write "serve sudo con la password", never ask the user to type `! sudo ...`, never stop the turn waiting for them to run it.
3. Batch every root operation the task needs into **one** `pkexec bash -c '...'` call, so only one prompt appears.
4. Use a long timeout (≥120000 ms): the command waits while the user types the password.
5. Before the call, say in one line what the prompt is for (e.g. "Ti appare Polkit: aggiungo l'utente a uucp").
6. Still ask for confirmation first if the operation is destructive or hard to undo (deleting data, formatting, overwriting system config). pkexec replaces *how* root is obtained, not the judgement about *whether* to do it.
7. If pkexec fails (dismissed, `Not authorized`, no agent), report the exact error and then ask — don't fall back to sudo.

## Common cases

- Serial device permission denied: `pkexec bash -c 'usermod -aG uucp giordi && setfacl -m u:giordi:rw /dev/ttyACM0'` (the group applies from the next login; the ACL works right away until the device is replugged).
- Packages: `pkexec pacman -S --noconfirm <pkg>`.
- Services: `pkexec systemctl restart <unit>`.
- Editing a system file: write the new version to the scratchpad, then `pkexec install -m 644 <tmp> /etc/<file>`.
