def strong_password(password):
    if len(password) < 8:
        return False
    has_uppercase = any(ch.isupper() for ch in password)
    has_lowercase = any(ch.islower() for ch in password)
    has_digit = any(ch.isdigit() for ch in password)
    has_symbol = any(not ch.isalnum() for ch in password)
    return has_uppercase and has_lowercase and has_digit and has_symbol

def find_vowel(text):
    vowel ="aeiou"
    return  sum(1 for ch in text.lower() if ch in vowel)

def clean_name(text):
    words = text.split()
    return " ".join(word.capitalize() for word in words)