# Password Strength Checker

A simple Python CLI tool to evaluate password strength, give improvement suggestions, and demonstrate hashing (SHA-256) for demo purposes.

## Features
- Scores passwords 0–100 based on length, character variety, and entropy estimate.
- Detects common weak passwords and simple sequences.
- Provides actionable suggestions to improve strength.
- Optional password generator helper.
- Small test file with sample passwords.

## Requirements
- Python 3.8+

## How to run
```bash
# Clone repository
git clone https://github.com/<your-username>/password-strength-checker.git
cd password-strength-checker

# Run interactive mode
python3 checker.py

# Check a single password
python3 checker.py -p "MyPassword123!"

# Show SHA-256 hash (demo only)
python3 checker.py -p "MyPassword123!" --hash

# Generate example password
python3 checker.py --generate

# Run simple tests
python3 tests.py
