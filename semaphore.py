from typing import List, Dict, Any
from models import Car, CarType, PassengerType
from car_station import CarStation


class Semaphore:
    def __init__(self):
        self._stations: List[CarStation] = []
        self._stats: Dict[str, Any] = {
            "ELECTRIC": 0,
            "GAS": 0,
            "PEOPLE": 0,
            "ROBOTS": 0,
            "DINING": 0,
            "NOT_DINING": 0,
            "CONSUMPTION": {"ELECTRIC": 0, "GAS": 0}
        }
    
    def create_stations(self) -> None:
        from implementations import PeopleDinner, RobotDinner, ElectricStation, GasStation
        
        station1 = CarStation(PeopleDinner(), ElectricStation())
        station2 = CarStation(RobotDinner(), GasStation())
        station3 = CarStation(RobotDinner(), ElectricStation())
        station4 = CarStation(PeopleDinner(), GasStation())
        
        self._stations = [station1, station2, station3, station4]
    
    def assign_car_to_station(self, car: Car) -> bool:
        from implementations import ElectricStation, GasStation, PeopleDinner, RobotDinner
        
        for station in self._stations:
            is_electric_station = isinstance(station.refueling_service, ElectricStation)
            is_gas_station = isinstance(station.refueling_service, GasStation)
            is_people_dining = isinstance(station.dining_service, PeopleDinner)
            is_robot_dining = isinstance(station.dining_service, RobotDinner)
            
            car_is_electric = car.type == CarType.ELECTRIC
            car_is_gas = car.type == CarType.GAS
            car_has_people = car.passengers == PassengerType.PEOPLE
            car_has_robots = car.passengers == PassengerType.ROBOTS
            
            if ((car_is_electric and is_electric_station) or 
                (car_is_gas and is_gas_station)):
                
                if car.is_dining:
                    if (car_has_people and is_people_dining) or \
                       (car_has_robots and is_robot_dining):
                        station.add_car(car)
                        self._update_stats(car)
                        return True
                else:
                    station.add_car(car)
                    self._update_stats(car)
                    return True
        
        return False
    
    def _update_stats(self, car: Car) -> None:
        if car.type == CarType.ELECTRIC:
            self._stats["ELECTRIC"] += 1
            self._stats["CONSUMPTION"]["ELECTRIC"] += car.consumption
        else:
            self._stats["GAS"] += 1
            self._stats["CONSUMPTION"]["GAS"] += car.consumption
        
        if car.passengers == PassengerType.PEOPLE:
            self._stats["PEOPLE"] += 1
        else:
            self._stats["ROBOTS"] += 1
        
        if car.is_dining:
            self._stats["DINING"] += 1
        else:
            self._stats["NOT_DINING"] += 1
    
    def serve_all_cars(self) -> None:
        print("\n" + "="*50)
        print("STARTING CAR SERVICE")
        print("="*50)
        
        for i, station in enumerate(self._stations, 1):
            if station.queue.size() > 0:
                print(f"\n{'='*30}")
                print(f"Station {i} ({station.dining_service.__class__.__name__} + "
                      f"{station.refueling_service.__class__.__name__}):")
                print(f"{'='*30}")
                station.serve_cars()
    
    def get_final_stats(self) -> Dict[str, Any]:
        from implementations import ElectricStation, GasStation
        
        electric_consumption = 0
        gas_consumption = 0
        
        for station in self._stations:
            if isinstance(station.refueling_service, ElectricStation):
                electric_consumption += station.refueling_service.get_total_consumption()
            elif isinstance(station.refueling_service, GasStation):
                gas_consumption += station.refueling_service.get_total_consumption()
        
        self._stats["CONSUMPTION"]["ELECTRIC"] = electric_consumption
        self._stats["CONSUMPTION"]["GAS"] = gas_consumption
        
        return self._stats