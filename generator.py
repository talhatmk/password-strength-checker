#!/usr/bin/env python3
import random
import string

SYMBOLS = "!@#$%^&*()-_=+[]{}\\|;:'\",<.>/?`~"

def generate_password(length=12):
    if length < 6:
        length = 6
    # ensure at least one of each category
    parts = [
        random.choice(string.ascii_lowercase),
        random.choice(string.ascii_uppercase),
        random.choice(string.digits),
        random.choice(SYMBOLS)
    ]
    if length > 4:
        choices = string.ascii_letters + string.digits + SYMBOLS
        parts += [random.choice(choices) for _ in range(length - 4)]
    random.shuffle(parts)
    return ''.join(parts)

if __name__ == "__main__":
    print(generate_password(14))
