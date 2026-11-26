def check_password(password):
    score = 0

    if len(password) >= 8:
        score += 1
    if any(ch.isupper() for ch in password):
        score += 1
    if any(ch.isdigit() for ch in password):
        score += 1
    if any(ch in "!@#$%^&*" for ch in password):
        score += 1

    if score == 4:
        return "Strong Password"
    elif score >= 2:
        return "Medium Password"
    else:
        return "Weak Password"

pwd = input("Enter your password: ")
print("Result:", check_password(pwd))
