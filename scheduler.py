import json
import os
from typing import List
from models import Car
from semaphore import Semaphore


class SynchronousScheduler:
    def __init__(self, input_file: str = "cars.json"):
        self.input_file = input_file
        self.semaphore = Semaphore()
        self.semaphore.create_stations()
    
    def load_cars_from_file(self) -> List[Car]:
        if not os.path.exists(self.input_file):
            print(f"File '{self.input_file}' does not exist.")
            return []
        
        with open(self.input_file, 'r') as f:
            data = json.load(f)
        
        cars = []
        if isinstance(data, list):
            for car_data in data:
                cars.append(Car.from_dict(car_data))
        else:
            cars.append(Car.from_dict(data))
        
        return cars
    
    def load_cars_from_folder(self, folder_path: str = "queue") -> List[Car]:
        cars = []
        
        if not os.path.exists(folder_path):
            print(f"Folder '{folder_path}' does not exist.")
            return cars
        
        for filename in os.listdir(folder_path):
            if filename.endswith('.json'):
                filepath = os.path.join(folder_path, filename)
                with open(filepath, 'r') as f:
                    car_data = json.load(f)
                    cars.append(Car.from_dict(car_data))
        
        return cars
    
    def run(self) -> None:
        print("Loading cars...")
        
        # Сначала пробуем загрузить из файла, потом из папки
        if os.path.exists(self.input_file):
            cars = self.load_cars_from_file()
        else:
            cars = self.load_cars_from_folder()
        
        if not cars:
            print("No cars found! Please create sample data first.")
            print("Run: python main.py --mode create-sample")
            return
        
        print(f"Loaded {len(cars)} cars")
        
        # Assign cars to stations
        print("\nAssigning cars to stations...")
        assigned_count = 0
        
        for car in cars:
            if self.semaphore.assign_car_to_station(car):
                assigned_count += 1
            else:
                print(f"Warning: Could not assign car {car.id} to any station")
        
        print(f"Successfully assigned {assigned_count}/{len(cars)} cars")
        
        # Serve all cars
        self.semaphore.serve_all_cars()
        
        # Print final statistics
        print("\n" + "="*50)
        print("FINAL STATISTICS")
        print("="*50)
        
        final_stats = self.semaphore.get_final_stats()
        print(json.dumps(final_stats, indent=2))