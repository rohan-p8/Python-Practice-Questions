
class InvalidPasswordError(Exception):
    pass


def check_pass():
    password = input("Enter a password: ")

    if len(password) < 8:
        raise InvalidPasswordError("Enter 8 character password !!!")
    
    return "Password is accepted"


print(check_pass())
