# Python Hash Identifier

A lightweight command-line tool written in Python to identify common cryptographic hash formats (MD5, SHA-1, SHA-256, SHA-512, bcrypt, etc.) using regular expressions and character length analysis.

## Features
- Identifies common hexadecimal and salted hash formats.
- Supports both interactive input and direct command-line arguments.
- Zero external dependencies (uses Python's built-in `re` and `sys` modules).

## Usage

**Option 1: Interactive Mode**
```bash
python hash_identifier.py