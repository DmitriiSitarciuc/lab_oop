from typing import Dict, Any
from interfaces import Queue, Dineable, Refuelable
from models import Car


class CarStation:
    def __init__(self, 
                 dining_service: Dineable, 
                 refueling_service: Refuelable):
        from implementations import ListQueue
        self.dining_service = dining_service
        self.refueling_service = refueling_service
        self.queue: Queue[Car] = ListQueue()
        self._stats: Dict[str, Any] = {
            "total_cars": 0,
            "with_dining": 0,
            "without_dining": 0
        }
    
    def add_car(self, car: Car) -> None:
        self.queue.enqueue(car)
        self._stats["total_cars"] += 1
        if car.is_dining:
            self._stats["with_dining"] += 1
        else:
            self._stats["without_dining"] += 1
    
    def serve_cars(self) -> None:
        while not self.queue.is_empty():
            car = self.queue.dequeue()
            print(f"\nServing car {car.id}:")
            print(f"  Type: {car.type.value}")
            print(f"  Passengers: {car.passengers.value}")
            print(f"  Needs dining: {car.is_dining}")
            print(f"  Consumption: {car.consumption}")
            
            self.refueling_service.refuel(str(car.id))
            
            # Используем абсолютный импорт
            from implementations import ElectricStation, GasStation
            if isinstance(self.refueling_service, ElectricStation):
                self.refueling_service.add_consumption(car.consumption)
            elif isinstance(self.refueling_service, GasStation):
                self.refueling_service.add_consumption(car.consumption)
            
            if car.is_dining:
                self.dining_service.serve_dinner(str(car.id))
            
            print(f"  Car {car.id} served successfully!")
    
    def get_stats(self) -> Dict[str, Any]:
        stats = self._stats.copy()
        stats.update({
            "dining_service_type": self.dining_service.__class__.__name__,
            "refueling_service_type": self.refueling_service.__class__.__name__,
            "cars_in_queue": self.queue.size()
        })
        return stats