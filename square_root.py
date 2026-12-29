import math

def square_root(number):
    if number < 0:
        return "Cannot calculate square root of a negative number"

    return math.sqrt(number)


print(square_root(25))
print(square_root(16))
print(square_root(-4))