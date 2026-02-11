#!/usr/bin/env python3
def check_plant_health(plant_name: str,
                       water_level: int, sunlight_hours: int) -> None:
    if not plant_name:
        raise ValueError("Plant name cannot be empty!")

    if water_level > 10:
        message = f"Water level {water_level} is too high (max 10)"
        raise ValueError(message)
    elif water_level < 1:
        message = f"Water level {water_level} is too low (min 1)"
        raise ValueError(message)

    if sunlight_hours > 12:
        message = f"Sunlight hours {sunlight_hours} is too high (max 12)"
        raise ValueError(message)
    elif sunlight_hours < 2:
        message = f"Sunlight hours {sunlight_hours} is too low (min 2)"
        raise ValueError(message)

    print(f"Plant '{plant_name}' is healthy!")


def test_plant_checks() -> None:
    print("Testing good values...")
    try:
        check_plant_health("tomato", 10, 4)
    except ValueError as e:
        print(f"Error: {e}")

    print("Testing empty plant name...")
    try:
        check_plant_health("", 10, 4)
    except ValueError as e:
        print(f"Error: {e}")

    print("Testing bad water level...")
    try:
        check_plant_health("tomato", 15, 4)
    except ValueError as e:
        print(f"Error: {e}")

    print("Testing bad sunlight hours...")
    try:
        check_plant_health("tomato", 10, 0)
    except ValueError as e:
        print(f"Error: {e}")


if __name__ == "__main__":
    print("=== Garden Plant Health Checker ===\n")
    test_plant_checks()
    print("\nAll error raising tests completed!")
