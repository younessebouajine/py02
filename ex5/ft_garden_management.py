#!/usr/bin/env python3

class GardenError(Exception):
    pass


class PlantError(GardenError):
    pass


class WaterError(GardenError):
    pass


class GardenManager:
    def __init__(self) -> None:
        self.plants = []

    def add_plant(self, plant_name: str, water_level: int,
                  sunlight_hours: int) -> None:
        if not plant_name:
            raise PlantError("Plant name cannot be empty!")

        self.plants.append({
            "name": plant_name,
            "water": water_level,
            "sun": sunlight_hours
        })
        print(f"Added {plant_name} successfully")

    def water_plants(self) -> None:
        print("Opening watering system")
        try:
            for plant in self.plants:
                print(f"Watering {plant['name']} - success")
        finally:
            print("Closing watering system (cleanup)")

    def check_plant_health(self) -> None:
        for plant in self.plants:
            try:
                if plant["water"] > 10:
                    message = (
                        f"Water level {plant['water']} "
                        f"is too high (max 10)"
                    )
                    raise WaterError(message)
                elif plant["water"] < 1:
                    message = (
                        f"Water level {plant['water']} "
                        f"is too low (min 1)"
                    )
                    raise WaterError(message)

                if plant["sun"] > 12:
                    message = (
                        f"Sunlight hours {plant['sun']} "
                        f"is too high (max 12)"
                    )
                    raise WaterError(message)
                elif plant["sun"] < 2:
                    message = (
                        f"Sunlight hours {plant['sun']} is too low (min 2)"
                    )
                    raise WaterError(message)

                message = (
                    f"{plant['name']}: healthy (water: "
                    f"{plant['water']}, sun: {plant['sun']}"
                )
                print(message)

            except GardenError as e:
                print(f"Error checking {plant['name']}: {e}")


def test_garden_management() -> None:
    garden = GardenManager()

    print("Adding plants to garden...")
    try:
        garden.add_plant("tomato", 5, 8)
    except GardenError as e:
        print(f"Error adding plant: {e}")

    try:
        garden.add_plant("lettuce", 15, 8)
    except GardenError as e:
        print(f"Error adding plant: {e}")

    try:
        garden.add_plant("", 5, 8)
    except GardenError as e:
        print(f"Error adding plant: {e}")

    print("Watering plants...")
    garden.water_plants()

    print("Checking plant health...")
    garden.check_plant_health()

    print("Testing error recovery...")
    try:
        raise GardenError("Not enough water in tank")
    except GardenError as e:
        print(f"Caught GardenError: {e}")
        print("System recovered and continuing...")


if __name__ == "__main__":
    print("=== Garden Management System === \n")
    test_garden_management()
    print("\nGarden management system test complete!")
