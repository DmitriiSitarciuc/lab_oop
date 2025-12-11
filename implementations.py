from typing import List, Optional, TypeVar
from interfaces import Queue, Dineable, Refuelable

T = TypeVar('T')  # Определяем снова для использования в этом файле


class ListQueue(Queue[T]):
    def __init__(self):
        self._items: List[T] = []
    
    def enqueue(self, item: T) -> None:
        self._items.append(item)
    
    def dequeue(self) -> T:
        if self.is_empty():
            raise IndexError("Queue is empty")
        return self._items.pop(0)
    
    def is_empty(self) -> bool:
        return len(self._items) == 0
    
    def size(self) -> int:
        return len(self._items)


class LinkedListQueue(Queue[T]):
    class _Node:
        def __init__(self, data: T):
            self.data = data
            self.next = None
    
    def __init__(self):
        self._front = None
        self._rear = None
        self._count = 0
    
    def enqueue(self, item: T) -> None:
        new_node = self._Node(item)
        if self._rear is None:
            self._front = self._rear = new_node
        else:
            self._rear.next = new_node
            self._rear = new_node
        self._count += 1
    
    def dequeue(self) -> T:
        if self.is_empty():
            raise IndexError("Queue is empty")
        data = self._front.data
        self._front = self._front.next
        if self._front is None:
            self._rear = None
        self._count -= 1
        return data
    
    def is_empty(self) -> bool:
        return self._front is None
    
    def size(self) -> int:
        return self._count


class ArrayQueue(Queue[T]):
    def __init__(self, capacity: int = 100):
        self._capacity = capacity
        self._items: List[Optional[T]] = [None] * capacity
        self._front = 0
        self._rear = -1
        self._count = 0
    
    def enqueue(self, item: T) -> None:
        if self._count == self._capacity:
            raise IndexError("Queue is full")
        self._rear = (self._rear + 1) % self._capacity
        self._items[self._rear] = item
        self._count += 1
    
    def dequeue(self) -> T:
        if self.is_empty():
            raise IndexError("Queue is empty")
        item = self._items[self._front]
        self._front = (self._front + 1) % self._capacity
        self._count -= 1
        return item
    
    def is_empty(self) -> bool:
        return self._count == 0
    
    def size(self) -> int:
        return self._count


class PeopleDinner(Dineable):
    def __init__(self):
        self._served_count = 0
    
    def serve_dinner(self, car_id: str) -> None:
        print(f"Serving dinner to people in car {car_id}")
        self._served_count += 1
    
    def get_served_count(self) -> int:
        return self._served_count


class RobotDinner(Dineable):
    def __init__(self):
        self._served_count = 0
    
    def serve_dinner(self, car_id: str) -> None:
        print(f"Serving dinner to robots in car {car_id}")
        self._served_count += 1
    
    def get_served_count(self) -> int:
        return self._served_count


class ElectricStation(Refuelable):
    def __init__(self):
        self._refueled_count = 0
        self._total_consumption = 0
    
    def refuel(self, car_id: str) -> None:
        print(f"Refueling electric car {car_id}")
        self._refueled_count += 1
    
    def add_consumption(self, consumption: int) -> None:
        self._total_consumption += consumption
    
    def get_refueled_count(self) -> int:
        return self._refueled_count
    
    def get_total_consumption(self) -> int:
        return self._total_consumption


class GasStation(Refuelable):
    def __init__(self):
        self._refueled_count = 0
        self._total_consumption = 0
    
    def refuel(self, car_id: str) -> None:
        print(f"Refueling gas car {car_id}")
        self._refueled_count += 1
    
    def add_consumption(self, consumption: int) -> None:
        self._total_consumption += consumption
    
    def get_refueled_count(self) -> int:
        return self._refueled_count
    
    def get_total_consumption(self) -> int:
        return self._total_consumption