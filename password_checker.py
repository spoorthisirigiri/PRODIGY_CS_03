import re

print("=" * 50)
print("        PASSWORD STRENGTH CHECKER")
print("=" * 50)

password = input("Enter your password: ")

score = 0

# Check length
if len(password) >= 8:
    score += 1

# Check uppercase
if re.search(r"[A-Z]", password):
    score += 1

# Check lowercase
if re.search(r"[a-z]", password):
    score += 1

# Check number
if re.search(r"\d", password):
    score += 1

# Check special character
if re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
    score += 1

print("\nPassword Analysis")
print("-" * 25)

print("Length (8+):", "✔" if len(password) >= 8 else "✘")
print("Uppercase:", "✔" if re.search(r"[A-Z]", password) else "✘")
print("Lowercase:", "✔" if re.search(r"[a-z]", password) else "✘")
print("Number:", "✔" if re.search(r"\d", password) else "✘")
print("Special Character:", "✔" if re.search(r"[!@#$%^&*(),.?\":{}|<>]", password) else "✘")

print("\nPassword Strength:")

if score <= 2:
    print("★☆☆☆☆  Weak")
elif score == 3:
    print("★★★☆☆  Medium")
elif score == 4:
    print("★★★★☆  Strong")
else:
    print("★★★★★  Very Strong")