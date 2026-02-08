#! /usr/bin/env python3
class GardenError(Exception):
    pass


class PlantError(GardenError):
    pass


class WaterError(GardenError):
    pass


def check_plant(plant_name: str, is_healthy: str) -> None:
    if not is_healthy:
        raise PlantError(f"The {plant_name} plant is wilting!")
    print(f"The {plant_name} plant is healthy!")


def check_water(water_level: int) -> None:
    if water_level < 10:
        raise WaterError("Not enough water in the tank!")
    print(f"Water level is sufficient: {water_level} liters")


def main() -> None:
    print("=== Custom Garden Errors Demo ===")
    try:
        check_plant("tomato", is_healthy=False)
    except PlantError as e:
        print(f"Caught PlantError: {e}")

    print("\nTesting WaterError...")
    try:
        check_water(water_level=5)
    except WaterError as e:
        print(f"Caught WaterError: {e}")

    print("\nTesting catching all garden errors...")
    try:
        check_plant("tomato", is_healthy=False)
    except GardenError as e:
        print(f"Caught a garden error: {e}")

    try:
        check_water(water_level=5)
    except GardenError as e:
        print(f"Caught a garden error: {e}")

    print("\nAll custom error types work correctly!")


if __name__ == "__main__":
    main()
