import json
import random
import time

CAR_TYPES = ["ELECTRIC", "GAS"]
PASSENGER_TYPES = ["PEOPLE", "ROBOTS"]
IS_DINING = [True, False]
CONSUMPTION_RANGE = (10, 50)


def generate_car(car_id):
    return {
        "id": car_id,
        "type": random.choice(CAR_TYPES),
        "passengers": random.choice(PASSENGER_TYPES),
        "isDining": random.choice(IS_DINING),
        "consumption": random.randint(*CONSUMPTION_RANGE)
    }


def generate_cars_json():
    """Generate 3 cars like in the example"""
    cars = [
        generate_car(1),
        generate_car(2),
        generate_car(3)
    ]
    
    # Adjust to match example
    cars[0]["type"] = "ELECTRIC"
    cars[0]["passengers"] = "PEOPLE"
    cars[0]["isDining"] = False
    cars[0]["consumption"] = 42
    
    cars[1]["type"] = "ELECTRIC"
    cars[1]["passengers"] = "PEOPLE"
    cars[1]["isDining"] = False
    cars[1]["consumption"] = 26
    
    cars[2]["type"] = "GAS"
    cars[2]["passengers"] = "ROBOTS"
    cars[2]["isDining"] = True
    cars[2]["consumption"] = 41
    
    return cars


if __name__ == "__main__":
    cars = generate_cars_json()
    
    # Print to console
    for car in cars:
        print(json.dumps(car))
    
    # Save to file
    with open("cars.json", "w") as f:
        json.dump(cars, f, indent=2)
    
    # Save individual files
    import os
    os.makedirs("queue", exist_ok=True)
    for i, car in enumerate(cars, 1):
        with open(f"queue/Car{i}.json", "w") as f:
            json.dump(car, f)
    
    print("\nGenerated cars.json and individual files in queue/ folder")