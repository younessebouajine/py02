#!/usr/bin/env python3
class GardenError(Exception):
    pass


class PlantError(GardenError):
    pass


class WaterError(GardenError):
    pass

class SunlightError(GardenError):
    pass


class GardenManager:
    def __init__(self):
        self.plants = []

    def add_plant(self, plant_name: str, water_level: int, sunlight_hours: int) -> None:
        if not plant_name:
            raise PlantError("Plant name cannot be empty!")
        if water_level < 1 or water_level > 10:
            raise WaterError(f"Water level {water_level} invalid (1-10)")
        if sunlight_hours < 2 or sunlight_hours > 12:
            raise SunlightError(f"Sunlight hours {sunlight_hours} invalid (2-12)")

        self.plants.append({
            "name": plant_name,
            "water": water_level,
            "sun": sunlight_hours
        })
        print(f"Added {plant_name} successfully")

    def water_plants(self) -> None:
        print("\nOpening watering system")
        try:
            for plant in self.plants:
                try:
                    if not plant["name"]:
                        raise PlantError("Invalid plant name!")
                    print(f"Watering {plant['name']} - success")
                except PlantError as e:
                    print(f"Error: {e}")
        finally:
            print("Closing watering system (cleanup)\n")

    def check_plant_health(self) -> None:
        print("Checking plant health...")
        for plant in self.plants:
            try:
                if not plant["name"]:
                    raise PlantError("Plant name cannot be empty!")
                if plant["water"] < 1 or plant["water"] > 10:
                    raise WaterError(f"Water level {plant['water']} is invalid for {plant['name']}")
                if plant["sun"] < 2 or plant["sun"] > 12:
                    raise SunlightError(f"Sunlight hours {plant['sun']} is invalid for {plant['name']}")
                print(f"{plant['name']}: healthy (water: {plant['water']}, sun: {plant['sun']})")
            except GardenError as e:
                print(f"Error checking {plant['name']}: {e}")

def test_garden_management():
    garden = GardenManager()

    print("\nAdding plants to garden...")
    try:
        garden.add_plant("tomato", 5, 8)
        garden.add_plant("lettuce", 15, 8)
    except GardenError as e:
        print(f"Error adding plant: {e}")

    try:
        garden.add_plant("", 5, 8)
    except GardenError as e:
        print(f"Error adding plant: {e}")

    print("\nWatering plants...")
    garden.water_plants()

    print("\nChecking plant health...")
    garden.check_plant_health()

    print("\nTesting error recovery...")
    try:
        raise GardenError("Not enough water in tank")
    except GardenError as e:
        print(f"Caught GardenError: {e}")
        print("System recovered and continuing...")

if __name__ == "__main__":
    print("=== Garden Management System ===\n")
    test_garden_management()
    print("\nGarden management system test complete!")