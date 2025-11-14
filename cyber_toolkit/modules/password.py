from zxcvbn import zxcvbn
from getpass import getpass
import bcrypt

def check_strength(password):
    result = zxcvbn(password)
    score = result["score"]
    if score == 3:
        response = "Strong enough password"
    elif score == 4:
        response = "Very strong password"
    else:
        feedback = result.get("feedback")
        warning = feedback.get("warning")
        suggestions = feedback.get("suggestions")
        response = "Weak password: Score of " + str(score)
        response += "\nWarning: " + warning
        response += "\nSugestions: "
        for suggestion in suggestions:
            response += " " + suggestion    
    return response

def hash_pw(password):
    salt = bcrypt.gensalt()
    hashed = bcrypt.hashpw(password.encode(), salt)
    return hashed

def verify_password(pw_attempt, hashed):
    if bcrypt.checkpw(pw_attempt.encode(), hashed):
        return "Password is correct."
    return "Access Denied"

if __name__ == "__main__":
    while True:
        passw = getpass("Enter the password: ")
        print(check_strength(passw))
        if check_strength(passw).startswith("Weak"):
            print("Choose a different password")
        else:
            break
    hashed_password = hash_pw(passw)
    print("Hashed password:", hashed_password)
    attempt = getpass("Re-enter the password to verify: ")
    print(verify_password(attempt, hashed_password))