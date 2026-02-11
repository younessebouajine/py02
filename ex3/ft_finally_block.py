#!/usr/bin/env python3

class GardenError(Exception):
    pass


class PlantError(GardenError):
    pass


def water_plants(plant_list: list) -> None:
    valid_plants = ["tomato", "lettuce", "carrots"]
    print("Opening watering system")
    try:
        for plant in plant_list:
            if not plant or plant not in valid_plants:
                raise PlantError(f"Cannot water {plant} - invalid plant!")
            print(f"Watering {plant}")
    finally:
        print("Closing watering system (cleanup)")


def test_watering_system() -> None:
    print("Testing normal watering...")
    try:
        plants = ["tomato", "lettuce", "carrots"]
        water_plants(plants)
        print("Watering completed successfully!")
    except PlantError as e:
        print(f"Error: {e}")

    print("\nTesting with error...")
    try:
        plants = ["tomato", None, "lettuce", "carrots"]
        water_plants(plants)
        print("Watering completed successfully!")
    except PlantError as e:
        print(f"Error: {e}")


def main() -> None:
    print("=== Garden Watering System ===\n")
    test_watering_system()
    print("\nCleanup always happens, even with errors!")


if __name__ == "__main__":
    main()
