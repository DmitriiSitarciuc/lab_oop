from abc import ABC, abstractmethod
from typing import Generic, TypeVar

T = TypeVar('T')  # Определяем здесь


class Queue(ABC, Generic[T]):
    @abstractmethod
    def enqueue(self, item: T) -> None:
        pass
    
    @abstractmethod
    def dequeue(self) -> T:
        pass
    
    @abstractmethod
    def is_empty(self) -> bool:
        pass
    
    @abstractmethod
    def size(self) -> int:
        pass


class Dineable(ABC):
    @abstractmethod
    def serve_dinner(self, car_id: str) -> None:
        pass


class Refuelable(ABC):
    @abstractmethod
    def refuel(self, car_id: str) -> None:
        pass