def is_strong_password(password):
    if len(password)<8:
        return False
    if not any(char.isdigit() for char in  password):
        return False
    if not any(char.isupper() for char in  password):
        return False
    if not any(char.islower() for char in  password):
        return False
    if not any(char in '!@#$^' for char in  password):
        return False

    return True
password = input("Enter the password:");

if is_strong_password(password):
    print("the possword is strong password");
else:
    print("weak password");