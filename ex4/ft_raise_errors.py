#!/usr/bin/env python3
class GardenError(Exception):
    pass


class PlantError(GardenError):
    pass


class WaterError(GardenError):
    pass

class SunlightError(GardenError):
    pass


def check_plant_health(plant_name: str, water_level: int, sunlight_hours: int) -> None:
    if not plant_name:
        raise PlantError("Plant name cannot be empty!")


    if water_level > 10:
        raise WaterError(f"Water level {water_level} is too high (max 10)")
    elif water_level < 1:
        raise WaterError(f"Water level {water_level} is to low (min 1)")


    if sunlight_hours > 12:
        raise SunlightError(f"Sunlight hours {sunlight_hours} is too high (max 12)")
    elif sunlight_hours < 2:
        raise SunlightError(f"Sunlight hours {sunlight_hours} is too low (min 2)")


    print(f"Plant '{plant_name}' is healthy!")

def test_plant_checks() -> None: 
    try:
        print("\nTesting good values...")
        check_plant_health("tomato", 10, 4)
    except (PlantError, WaterError, SunlightError) as e:
        print(f"Error: {e}")

    try:
        print("\nTesting empth plant name...")
        check_plant_health("", 10, 4)
    except (PlantError, WaterError, SunlightError) as e:
        print(f"Error: {e}")

    try:
        print("\nTesting bad water level...")
        check_plant_health("tomato", 15, 4)
    except (PlantError, WaterError, SunlightError) as e:
        print(f"Error: {e}")

    try:
        print("\nTesting bad sunlight hours...")
        check_plant_health("tomato", 10, 0)
    except (PlantError, WaterError, SunlightError) as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    print("=== Garden Plant Health Checker ===\n")
    test_plant_checks()
    print("\nAll error raising tests completed!")