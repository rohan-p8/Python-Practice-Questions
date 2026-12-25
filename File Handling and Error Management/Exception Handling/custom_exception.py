class Insufficient_Balance_Error(Exception):
    pass

balance = 500
withdraw = 1000

if withdraw > balance:

    raise Insufficient_Balance_Error("Not enough money")