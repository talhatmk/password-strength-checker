#!/usr/bin/env python3
"""
Password Strength Checker
Simple CLI tool that scores a password and gives improvement suggestions.
"""

import argparse
import math
import re
import sys
import hashlib
from collections import namedtuple

Result = namedtuple("Result", ["score", "rating", "suggestions", "details"])

COMMON_PASSWORDS = {
    "123456", "password", "123456789", "12345678", "12345",
    "qwerty", "abc123", "football", "111111", "monkey"
}

SYMBOLS = r"!@#$%^&*()-_=+[{]}\\|;:'\",<.>/?`~"

def entropy_estimate(password: str) -> float:
    """Rough entropy estimate based on char set size and length (bits)."""
    pool = 0
    if re.search(r"[a-z]", password): pool += 26
    if re.search(r"[A-Z]", password): pool += 26
    if re.search(r"[0-9]", password): pool += 10
    if re.search(rf"[{re.escape(SYMBOLS)}]", password): pool += len(SYMBOLS)
    if pool == 0:
        return 0.0
    return math.log2(pool) * len(password)

def score_password(password: str) -> Result:
    pw = password or ""
    suggestions = []
    details = {}

    # quick checks
    if pw.lower() in COMMON_PASSWORDS or any(common in pw.lower() for common in COMMON_PASSWORDS):
        suggestions.append("Avoid common passwords or simple sequences (e.g., '123456', 'password').")
        common_flag = True
    else:
        common_flag = False

    length = len(pw)
    has_lower = bool(re.search(r"[a-z]", pw))
    has_upper = bool(re.search(r"[A-Z]", pw))
    has_digit = bool(re.search(r"[0-9]", pw))
    has_symbol = bool(re.search(rf"[{re.escape(SYMBOLS)}]", pw))
    has_repeat = bool(re.search(r"(.)\1\1", pw))  # three same chars in a row
    has_keyboard_seq = bool(re.search(r"(?:1234|2345|3456|abcd|qwer|asdf|zxcv)", pw.lower()))

    # entropy based score
    ent = entropy_estimate(pw)
    details["entropy_bits_estimate"] = round(ent, 2)

    # scoring components (0-100)
    score = 0

    # length contribution (max 40)
    # prefer length >= 12
    if length >= 12:
        score += 40
    else:
        score += max(0, (length / 12) * 40)

    # character variety (max 30)
    variety = sum([has_lower, has_upper, has_digit, has_symbol])
    score += (variety / 4) * 30

    # entropy bonus (max 20)
    # entropy bits over 40 considered very strong
    score += min(20, (ent / 40) * 20)

    # penalties
    penalty = 0
    if common_flag:
        penalty += 30
    if has_repeat:
        penalty += 10
        suggestions.append("Avoid repeated characters like 'aaa' or '111'.")
    if has_keyboard_seq:
        penalty += 10
        suggestions.append("Avoid obvious sequences (e.g., '1234', 'abcd', 'qwer').")
    if length < 8:
        penalty += 15
        suggestions.append("Make the password longer (at least 8 characters, preferably 12+).")

    score -= penalty
    score = max(0, min(100, score))

    # Rating
    if score >= 85:
        rating = "Very Strong"
    elif score >= 70:
        rating = "Strong"
    elif score >= 50:
        rating = "Moderate"
    elif score >= 30:
        rating = "Weak"
    else:
        rating = "Very Weak"

    # Suggestions for improvement
    if not has_upper:
        suggestions.append("Add uppercase letters (A-Z).")
    if not has_lower:
        suggestions.append("Add lowercase letters (a-z).")
    if not has_digit:
        suggestions.append("Add digits (0-9).")
    if not has_symbol:
        suggestions.append("Add symbols (e.g., !@#$%).")
    if length < 16 and rating != "Very Strong":
        suggestions.append("Consider using a passphrase (4+ random words) or increase length to 16+ for best security.")
    if not suggestions:
        suggestions.append("No suggestions — your password looks good. Use a password manager to store it safely.")

    details.update({
        "length": length,
        "has_lower": has_lower,
        "has_upper": has_upper,
        "has_digit": has_digit,
        "has_symbol": has_symbol,
        "common_password_flag": common_flag,
        "penalty_points": penalty,
        "variety_score_components": variety
    })

    return Result(score=round(score), rating=rating, suggestions=suggestions, details=details)

def hash_password(password: str) -> str:
    """Return SHA-256 hash for demonstration (do NOT store plaintext)."""
    return hashlib.sha256(password.encode("utf-8")).hexdigest()

def interactive_mode():
    print("Password Strength Checker (interactive). Type 'exit' to quit.\n")
    while True:
        try:
            pw = input("Enter password: ")
        except (EOFError, KeyboardInterrupt):
            print("\nExiting.")
            break
        if pw.lower() in ("exit", "quit"):
            break
        res = score_password(pw)
        print("\nScore: {} / 100  ({})".format(res.score, res.rating))
        print("Details:", res.details)
        print("Suggestions:")
        for s in res.suggestions:
            print(" -", s)
        print("-" * 40)

def main():
    parser = argparse.ArgumentParser(description="Password Strength Checker")
    parser.add_argument("-p", "--password", help="Password to check. If omitted, runs interactive mode.")
    parser.add_argument("-g", "--generate", action="store_true", help="Show an example generated password using generator.py")
    parser.add_argument("--hash", action="store_true", help="Show SHA-256 hash of the password (demo only).")
    args = parser.parse_args()

    if args.generate:
        try:
            from generator import generate_password
            print("Example generated password:", generate_password(length=14))
        except Exception as e:
            print("Generator not available:", e)
        return

    if not args.password:
        interactive_mode()
        return

    res = score_password(args.password)
    print("Password:", "*" * len(args.password))
    print("Score: {} / 100".format(res.score))
    print("Rating:", res.rating)
    print("Details:")
    for k, v in res.details.items():
        print(f"  {k}: {v}")
    print("\nSuggestions:")
    for s in res.suggestions:
        print(" -", s)

    if args.hash:
        print("\nSHA-256 (demo):", hash_password(args.password))

if __name__ == "__main__":
    main()
