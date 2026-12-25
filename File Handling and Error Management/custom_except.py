
class InvalidPasswordError(Exception):
    pass


def check_pass(password):

    if len(password) < 8:
        raise InvalidPasswordError("Enter 8 character password !!!")
    
    return "Password is accepted"


try:
    password = input("Enter a password: ")
    print(check_pass(password))

except InvalidPasswordError as error:
    print(error)
