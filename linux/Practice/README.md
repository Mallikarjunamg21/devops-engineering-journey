# Linux Fundamentals Practice

Work through these exercises in a Linux terminal. They use a `linux-practice`
folder under your home directory so test files stay separate from system
files.

## 1. Explore the terminal

```bash
pwd
whoami
ls -la
```

`pwd` shows the current directory, `whoami` shows the active username, and
`ls -la` lists visible and hidden entries with details.

## 2. Create, copy, and rename files

```bash
mkdir -p ~/linux-practice/test_dir
cd ~/linux-practice
printf 'Linux practice\nFind this line with grep\n' > test_dir/example.txt
cp test_dir/example.txt test_dir/copy.txt
mv test_dir/copy.txt test_dir/renamed.txt
ls -l test_dir
```

Check that `example.txt` and `renamed.txt` are listed. `cp` leaves the original
in place; `mv` changes the source name or location.

## 3. Read and search text

```bash
cat test_dir/example.txt
head -n 1 test_dir/example.txt
tail -n 1 test_dir/example.txt
grep -n 'grep' test_dir/example.txt
grep 'root' /etc/passwd
```

The last command searches the local account database. It may show a system
account named `root`; do not edit `/etc/passwd` for this exercise.

## 4. Archive a practice directory

```bash
zip -r test_dir.zip test_dir
unzip -l test_dir.zip
unzip test_dir.zip -d unzipped_dir
```

`zip` creates an archive, `unzip -l` lists its contents without extracting,
and `-d` chooses the extraction directory. Install `zip` and `unzip` using
your distribution's package manager if they are missing.

## 5. Inspect and change permissions

```bash
touch test_dir/secure.txt
chmod 444 test_dir/secure.txt
ls -l test_dir/secure.txt
chmod 644 test_dir/secure.txt
```

The first mode makes the file read-only for all users. The final command
restores owner write access. Avoid `chmod 777` as a default: it grants
everyone read, write, and execute permissions.

## 6. Use a shell variable

```bash
export MY_VAR="Hello, Linux!"
echo "$MY_VAR"
```

The variable is available in this shell session and in programs started from
it. Opening a new terminal usually starts a new session.

## 7. Optional download exercise

`wget` may need to be installed first:

```bash
wget https://www.w3.org/WAI/ER/tests/xhtml/testfiles/resources/pdf/dummy.pdf
```

## Review questions

1. What is the difference between an absolute path and a relative path?
2. How does `cp` differ from `mv`?
3. What do the digits in permission mode `644` represent?
4. Why is `grep PATTERN FILE` simpler than `cat FILE | grep PATTERN`?
5. Why should practice commands avoid modifying files under `/etc`?

## Existing practice examples

The files beside this README are artifacts from the earlier command exercises:

- `example.txt` — sample text for `cat`, `head`, `tail`, and `grep`.
- `renamed_example.txt` and `shortcut_example.txt` — file-operation examples.
- `zip_example.zip` and `practice_example.zip` — practice archives.
- `unzip_files/` — extracted archive contents.
- `dummy.pdf` — downloaded sample file.

The sample names document the earlier practice; use the commands above to
repeat the exercises in your own `~/linux-practice` directory.
