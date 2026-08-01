#!/usr/bin/env python3
"""
Strong Password Generator
Generates cryptographically secure random passwords or passphrases.
"""

import secrets
import string
import argparse

# A small built-in wordlist for passphrase mode.
# For production use, swap this for the full EFF diceware wordlist.
WORDLIST = [
    "correct", "horse", "battery", "staple", "velvet", "tunnel", "mango",
    "bicycle", "cloud", "pepper", "granite", "willow", "canyon", "ember",
    "harbor", "lantern", "meadow", "orbit", "quartz", "ripple", "summit",
    "thistle", "umbra", "violet", "whisper", "yonder", "zephyr", "amber",
    "birch", "coral", "delta", "ember", "fjord", "glacier", "haven"
]


def generate_random_password(length: int = 16, use_symbols: bool = True) -> str:
    """Generate a cryptographically secure random password."""
    if length < 8:
        raise ValueError("Password length should be at least 8 characters.")

    alphabet = string.ascii_letters + string.digits
    if use_symbols:
        alphabet += "!@#$%^&*()-_=+[]{}"

    # Ensure at least one of each character class for stronger guarantees
    password_chars = [
        secrets.choice(string.ascii_uppercase),
        secrets.choice(string.ascii_lowercase),
        secrets.choice(string.digits),
    ]
    if use_symbols:
        password_chars.append(secrets.choice("!@#$%^&*()-_=+[]{}"))

    remaining = length - len(password_chars)
    password_chars += [secrets.choice(alphabet) for _ in range(remaining)]

    # Shuffle securely so the guaranteed chars aren't always at the start
    secrets.SystemRandom().shuffle(password_chars)
    return "".join(password_chars)


def generate_passphrase(num_words: int = 4, separator: str = "-", add_number: bool = True) -> str:
    """Generate a passphrase from random words."""
    words = [secrets.choice(WORDLIST).capitalize() for _ in range(num_words)]
    passphrase = separator.join(words)
    if add_number:
        passphrase += separator + str(secrets.randbelow(90) + 10)
    return passphrase


def main():
    parser = argparse.ArgumentParser(description="Generate strong passwords or passphrases.")
    parser.add_argument("--mode", choices=["random", "passphrase"], default="random",
                         help="Type of password to generate.")
    parser.add_argument("--length", type=int, default=16,
                         help="Length for random password mode (default: 16).")
    parser.add_argument("--words", type=int, default=4,
                         help="Number of words for passphrase mode (default: 4).")
    parser.add_argument("--no-symbols", action="store_true",
                         help="Exclude symbols from random password mode.")
    parser.add_argument("--count", type=int, default=1,
                         help="Number of passwords to generate.")

    args = parser.parse_args()

    for _ in range(args.count):
        if args.mode == "random":
            print(generate_random_password(length=args.length, use_symbols=not args.no_symbols))
        else:
            print(generate_passphrase(num_words=args.words))


if __name__ == "__main__":
    main()
