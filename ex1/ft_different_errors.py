#!/usr/bin/env python3
def garden_operations(operation: str) -> None:
    if operation == "value":
        int("abc")
    elif operation == "zero":
        10 / 0
    elif operation == "file":
        open("missing.txt", "r")
    elif operation == "key":
        plants = {"onioin": 1}
        plants["missing_plant"]


def test_error_types():
    try:
        garden_operations("value")
    except ValueError:
        message = (
            "Testing ValueError...\n"
            "Caught ValueError: invalid literal for int()\n"
        )
        print(message)
    try:
        garden_operations("zero")
    except ZeroDivisionError:
        message1 = (
            "Testing ZeroDivisionError...\n"
            "Caught ZeroDivisionError: division by zero\n"
        )
        print(message1)
    try:
        garden_operations("file")
    except FileNotFoundError:
        message3 = (
            "Testing FileNotFoundError...\n"
            "Caught FileNotFoundError: No such file 'missing.txt'\n"
        )
        print(message3)
    try:
        garden_operations("key")
    except KeyError:
        message4 = (
            "Testing KeyError...\n"
            "Caught KeyError: 'missing\\_plant'\n"
        )
        print(message4)
    try:
        garden_operations("value")
    except (ValueError, ZeroDivisionError, FileNotFoundError, KeyError):
        message5 = (
            "Testing multiple errors together...\n"
            "Caught an error, but program continues!\n"
        )
        print(message5)


if __name__ == "__main__":
    print("=== Garden Error Types Demo ===\n")
    test_error_types()
    print("All error types tested successfully!")
