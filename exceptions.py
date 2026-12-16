try:
    print(10 / 0)                       # this causes an error
except ZeroDivisionError:
    print("Cannot divide by zero")
finally:
    print("Done")                       # always runs