#!/usr/bin/env python3
import math

try:
    number = float(input("Give me a number: "))
    print(math.ceil(number))
except (ValueError, OverflowError):
    print("Please enter a number.")
