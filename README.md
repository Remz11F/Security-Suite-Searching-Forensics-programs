# Security Suite – File Search & Forensics Tool

A command-line Python program that combines a simple user login system with two basic filesystem forensics utilities: locating a file anywhere on the system, and measuring how many files and bytes a directory tree contains.

## What It Does

After registering and logging in, a user can:

1. **Search for a file** – enter a filename and the program walks the entire filesystem, starting at `/`, until it finds a match and prints its full path.
2. **Count files and bytes** – enter a directory and the program reports the total number of files beneath it and their combined size in bytes.

Both features use a **breadth-first traversal** (a `queue.Queue` of directories) rather than recursion. This avoids recursion-depth limits on deep directory trees. Directories the user isn't allowed to read are reported and skipped, so the scan keeps going.

### Authentication

- **Register** – usernames must be at least 4 characters and passwords at least 7. Accounts are saved to `login_details.txt`.
- **Login** – users get 3 attempts, then return to the main menu.
- **Logout** – returns to the main menu.

## Requirements

- Python 3.6+ (only the standard library is used)

## Usage

```bash
python3 sytemprogramfinal.py
```

```
Welcome to Security Suite:
1. Register
2. Login
3. Quit
```

Register an account first, then log in to reach the tools menu:

```
What would you like to do?
1. Search for a file
2. Count files and bytes
3. Logout
```

> **Tip:** Searching from `/` can take a long time on a large system, and without root many directories will show "Permission denied".

## Project Structure

| File | Purpose |
|------|---------|
| `sytemprogramfinal.py` | The whole application: menus, register/login, file search, file/byte counter |
| `login_details.txt` | Created at runtime to store registered accounts |

## Known Limitations / Possible Improvements

This was built as a learning project. Known gaps include:

- **Passwords are stored in plaintext** in `login_details.txt`. A real system should hash them with a slow hash such as `bcrypt`, `scrypt` or `hashlib.pbkdf2_hmac`, adding a per-user salt.
- Usernames aren't checked for duplicates, and a comma in a username or password breaks the file format.
- Logging in before anyone has registered crashes the program, because `login_details.txt` doesn't exist yet.
- The file search stops at the first match and only compares exact filenames. Possible additions: wildcard or regex matching, and hashing matched files (MD5/SHA-256) for forensic integrity checks.
- The program follows symlinks, which can cause loops. `os.scandir()` with `follow_symlinks=False` would avoid this.
