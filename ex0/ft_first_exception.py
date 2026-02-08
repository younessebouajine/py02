#!/usr/bin/env python3

def check_temperature(temp_str: str) -> int | None:
    try:
        temperature = int(temp_str)
        if (temperature < 0):
            print(f"Error: {temperature}°C is too cold for plants (min 0°C)\n")
        elif (temperature > 40):
            print(f"Error: {temperature}°C is too hot for plants (max 40°C)\n")
        else:
            print(f"temperature {temperature}°C is perfect for plants!\n")
            return temperature
    except ValueError:
        print(f"Error: \'{temp_str}\' is not a valid number\n")


if __name__ == "__main__":
    print("=== Garden temperature Checker ===\n")
    print("Testing temperature: 25")
    check_temperature("25")
    print("Testing temperature: abc")
    check_temperature("abc")
    print("Testing temperature: 100")
    check_temperature("100")
    print("Testing temperature: -50")
    check_temperature("-50")
    print("All tests completed - program didn't crash!")
