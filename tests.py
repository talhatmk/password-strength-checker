from checker import score_password

samples = {
    "123456": "Very Weak",
    "Password123": "Weak",
    "P@ssword123!": "Moderate",
    "S0m3$tr0ngP@ss!": "Strong",
    "correct horse battery staple": "Very Strong"  # passphrase example
}

for pw, expected in samples.items():
    res = score_password(pw)
    print(f"{pw[:20]:<25} -> {res.score:3d} ({res.rating})  Expected: {expected}")
