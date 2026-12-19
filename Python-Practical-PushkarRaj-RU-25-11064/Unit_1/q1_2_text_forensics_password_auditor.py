# Name: Pushkar Raj
# Roll Number (ERP): RU-25-11064
# Email: pushkar.raj@rungta.org
# Unit: 1 | Question: 1.2

import re

PUNCTUATION = ".,!?;:\"'()[]{}"


def mask_token(token):
    if "@" in token:
        local, domain = token.split("@", 1)
        return local[:1] + "*" * (len(local) - 1) + "@" + domain
    digit_count = sum(ch.isdigit() for ch in token)
    if digit_count >= 10:
        masked = ""
        seen = 0
        for ch in token:
            if ch.isdigit():
                seen += 1
                masked += ch if seen > digit_count - 4 else "*"
            else:
                masked += ch
        return masked
    return token


def password_report(password):
    rules = [
        ("Length of at least 10 characters", len(password) >= 10),
        ("Contains both uppercase and lowercase letters",
         any(c.isupper() for c in password) and any(c.islower() for c in password)),
        ("Contains at least one digit", any(c.isdigit() for c in password)),
        ("Contains at least one symbol",
         any(not c.isalnum() and not c.isspace() for c in password)),
        ("Contains no spaces", " " not in password),
    ]
    return rules


text = input("Enter a multi-word paragraph: ").strip()
password = input("Enter a candidate password: ")

raw_words = text.split()
words = [w.strip(PUNCTUATION) for w in raw_words if w.strip(PUNCTUATION)]
# A sentence ends at . ! or ? followed by whitespace or end of text,
# so dots inside e-mail addresses or decimals are not counted.
sentences = [s for s in re.split(r"[.!?]+(?:\s+|$)", text) if s.strip()]

uppercase = sum(c.isupper() for c in text)
lowercase = sum(c.islower() for c in text)
digits = sum(c.isdigit() for c in text)
spaces = sum(c.isspace() for c in text)
special = len(text) - uppercase - lowercase - digits - spaces

palindromes = []
for word in words:
    lowered = word.lower()
    if len(lowered) > 1 and lowered == lowered[::-1] and lowered not in palindromes:
        palindromes.append(lowered)

reversed_words = [word[::-1] for word in words]
masked_preview = " ".join(mask_token(token) for token in raw_words)

print("\n" + "=" * 50)
print("TEXT FORENSICS REPORT")
print("=" * 50)
print(f"Word count        : {len(words)}")
print(f"Sentence count    : {len(sentences)}")
print("\nCharacter breakdown")
print(f"  Uppercase letters : {uppercase}")
print(f"  Lowercase letters : {lowercase}")
print(f"  Digits            : {digits}")
print(f"  Special symbols   : {special}")
print(f"  Spaces            : {spaces}")
print(f"\nPalindrome words  : {', '.join(palindromes) if palindromes else 'None'}")
print(f"Reversed words    : {' '.join(reversed_words)}")
print(f"Masked preview    : {masked_preview}")

print("\n" + "=" * 50)
print("PASSWORD POLICY AUDIT")
print("=" * 50)
rules = password_report(password)
score = 0
for description, passed in rules:
    score += passed
    print(f"  [{'PASS' if passed else 'FAIL'}] {description}")

labels = {0: "Very Weak", 1: "Very Weak", 2: "Weak", 3: "Moderate", 4: "Strong", 5: "Very Strong"}
print(f"\nStrength score: {score}/5 ({labels[score]})")
