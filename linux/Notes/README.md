# Linux Fundamentals — Revision Notes

Beginner reference notes for navigating a Linux system and working safely at
the command line. DevOps and cloud operations are intentionally out of scope
for this first learning stage.

## 1. The shell and commands

A shell reads commands and starts programs. Bash is a common Linux shell. A
command is generally written as:

```text
command [options] [arguments]
```

For example, `ls -la /var/log` runs `ls`, passes the `-la` options, and asks it
to list `/var/log`.

- `pwd` — print the current working directory.
- `whoami` — print the current user name.
- `history` — show commands entered in the current shell history.
- `man COMMAND` — open a command's manual page; press `q` to exit.
- `COMMAND --help` — show concise usage information when supported.

Spaces separate arguments. Quote paths and values containing spaces:

```bash
cd "$HOME/My Projects"
```

`$HOME` expands to the user's home directory. `~` is also commonly used as a
home-directory shortcut.

## 2. Linux paths and important directories

Linux has one directory tree rooted at `/`. A leading slash makes a path
absolute; a path without it is interpreted relative to the current directory.

- `.` — current directory.
- `..` — parent directory.
- `/home` — home directories for regular users.
- `/etc` — system and service configuration.
- `/var` — changing data, including many logs and caches.
- `/tmp` — temporary files; system cleanup policies may remove them.
- `/usr` — many installed programs and shared resources.
- `/dev` — device interfaces.
- `/proc` — virtual information about processes and the running kernel.

Use `pwd` to orient yourself before running commands that change or remove
files.

## 3. Files and directories

- `ls` lists directory entries; `ls -la` includes hidden entries and details.
- `mkdir name` creates a directory. `mkdir -p path/to/name` creates missing
  parent directories too.
- `touch file` creates an empty file if absent or updates its modification
  time.
- `cp source destination` copies a file.
- `mv source destination` moves or renames a file.
- `rm file` removes a file. Check the path before using it; removed files may
  not be recoverable.
- `rmdir directory` removes an empty directory.

Hidden names begin with a dot, such as `.profile`. `ls -a` displays them.

## 4. Reading, searching, and redirecting

- `cat file` prints a file; it is best for short files.
- `less file` opens a scrollable viewer; press `q` to exit.
- `head -n 5 file` prints the first five lines.
- `tail -n 5 file` prints the last five lines.
- `grep -n 'pattern' file` prints matching lines with their line numbers.
- `grep -i 'pattern' file` ignores letter case.

The pipe `|` sends one command's output to another command:

```bash
grep -i 'error' application.log | tail -n 10
```

Redirection writes output to a file. `>` replaces the destination's contents;
`>>` appends:

```bash
printf 'first line\n' > sample.txt
printf 'second line\n' >> sample.txt
```

Use redirection carefully: `>` truncates an existing file immediately.

## 5. Users, groups, and permissions

Linux assigns each file an owner and a group. `ls -l` displays permissions,
owner, group, size, and modification time. The permission characters apply to
three classes:

```text
owner | group | others
 rwx  |  rwx  |  rwx
```

For regular files, `r` means read, `w` means write, and `x` means execute.
Numeric permissions add values: read = 4, write = 2, execute = 1. Therefore:

- `644` = owner can read/write; group and others can read.
- `600` = only the owner can read/write.
- `755` = owner can read/write/execute; group and others can read/execute.
- `444` = everyone can read; nobody can write or execute.

`chmod 644 file` changes permissions. `chown user:group file` changes
ownership and generally requires administrative privileges. Use `sudo` only
for a specific trusted command and follow the principle of least privilege.
Avoid broad permissions such as `777`.

Useful identity commands:

- `id` — user and group IDs.
- `groups` — groups for the current user.
- `whoami` — current effective user name.

## 6. Processes and system resources

- `ps` or `ps aux` lists processes.
- `top` provides a live view of processes and resource usage; press `q` to
  exit.
- `free -h` summarizes memory.
- `df -h` summarizes filesystem free space.
- `du -sh PATH` summarizes space used by a path.
- `uptime` shows how long the system has been running and load averages.

If a process must be stopped, identify its PID first and send a normal
termination signal with `kill PID`. Do not guess the PID or terminate system
processes blindly.

## 7. Services and logs

Many current Linux distributions use systemd:

- `systemctl status SERVICE` checks a service.
- `systemctl start SERVICE` starts it.
- `systemctl stop SERVICE` stops it.
- `journalctl -u SERVICE` views that service's system journal entries.
- `journalctl -n 50` shows recent journal entries.

Service names and available commands can differ by distribution. Read status
and logs before attempting a restart; restarting a service can interrupt
users.

## 8. Basic networking

- `ip addr` displays network interfaces and addresses.
- `ip route` displays the routing table.
- `ss -tulpn` lists listening sockets; some process details may require
  elevated privileges.
- `getent hosts example.com` checks name resolution using system databases.
- `ping -c 4 HOST` sends four diagnostic packets where ICMP is permitted.
- `curl -I URL` requests response headers from a web server.

A failed `ping` alone does not prove a host is down; firewalls may block ICMP.
Check name resolution, routes, service ports, and application responses as
separate layers.

## 9. Packages and distributions

Package commands differ across Linux families:

- Debian/Ubuntu: `apt search NAME`, `sudo apt install NAME`.
- Fedora/RHEL family: `dnf search NAME`, `sudo dnf install NAME`.

Use the package manager configured for the operating system. Review the
requested packages before confirming an installation, and avoid copying
commands from a different distribution without checking them.

## 10. Environment variables and shell scripts

View a variable with `echo "$NAME"` or `printenv NAME`. Set and export a
variable for the current shell and child processes with:

```bash
export APP_ENV="development"
```

Use descriptive custom names. Do not overwrite system-provided variables
such as `USER` or `PATH` unless you understand the consequences.

A Bash script commonly starts with a shebang and stops on command failures:

```bash
#!/usr/bin/env bash
set -euo pipefail
printf 'Hello, %s\n' "${USER:-there}"
```

Run it with `bash script.sh`, or mark it executable with `chmod +x script.sh`
and run `./script.sh`. Quote variable expansions, especially when they may
contain spaces.

## Safe learning habits

1. Practice in a directory you own, not in `/etc`, `/usr`, or other system
   locations.
2. Check `pwd` and `ls` before changing or deleting files.
3. Read a command's manual or help before using unfamiliar options.
4. Understand the effects of `sudo`, `>`, `rm`, and permission changes first.
5. Prefer narrow permissions and commands that affect only the intended
   target.
