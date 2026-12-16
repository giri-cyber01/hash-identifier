import re
import sys

# Common hash patterns mapped by (Regex Pattern, Character Length): Hash Type
HASH_TYPES = [
    (r"^[a-fA-F0-9]{32}$", "MD5 / NTLM"),
    (r"^[a-fA-F0-9]{40}$", "SHA-1"),
    (r"^[a-fA-F0-9]{56}$", "SHA-224"),
    (r"^[a-fA-F0-9]{64}$", "SHA-256"),
    (r"^[a-fA-F0-9]{96}$", "SHA-384"),
    (r"^[a-fA-F0-9]{128}$", "SHA-512"),
    (r"^\$2[ayb]\$.{56}$", "bcrypt"),
    (r"^\$6\$.{8,16}\$[a-zA-Z0-9./]{86}$", "SHA-512 Crypt (Linux)"),
]

def identify_hash(hash_string: str) -> list[str]:
    """Matches a hash string against known regex patterns."""
    cleaned_hash = hash_string.strip()
    matches = []

    for pattern, name in HASH_TYPES:
        if re.match(pattern, cleaned_hash):
            matches.append(name)

    return matches

def main():
    print("--- Python Hash Identifier ---")
    
    # Allow passing hash via command line argument or interactive prompt
    if len(sys.argv) > 1:
        target_hash = sys.argv[1]
    else:
        target_hash = input("Enter the hash string to identify: ")

    results = identify_hash(target_hash)

    if results:
        print(f"\n[+] Possible Hash Type(s) for '{target_hash}':")
        for hash_type in results:
            print(f"    - {hash_type}")
    else:
        print(f"\n[-] Unknown hash format (Length: {len(target_hash.strip())}).")

if __name__ == "__main__":
    main()