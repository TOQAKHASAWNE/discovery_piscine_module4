#!/usr/bin/env python3
def clean(number):
    if number.is_integer():
        return int(number)
    return number


try:
    first = float(input("Give me the first number: "))
    second = float(input("Give me the second number: "))
    print("Thank you!")
    a = clean(first)
    b = clean(second)
    print(f"{a} + {b} = {clean(first + second)}")
    print(f"{a} - {b} = {clean(first - second)}")
    if second == 0:
        print(f"{a} / {b} = impossible (division by zero)")
    else:
        print(f"{a} / {b} = {clean(first / second)}")
    print(f"{a} * {b} = {clean(first * second)}")
except ValueError:
    print("Please enter numbers only.")
