import unittest
from models import Car, CarType, PassengerType
from implementations import ListQueue, PeopleDinner, ElectricStation
from car_station import CarStation
from semaphore import Semaphore


class TestQueueImplementations(unittest.TestCase):
    def test_list_queue(self):
        queue = ListQueue()
        queue.enqueue(1)
        queue.enqueue(2)
        self.assertEqual(queue.dequeue(), 1)
        self.assertEqual(queue.dequeue(), 2)


class TestCarStation(unittest.TestCase):
    def test_car_station_creation(self):
        dinner = PeopleDinner()
        station = ElectricStation()
        car_station = CarStation(dinner, station)
        
        car = Car(1, CarType.ELECTRIC, PassengerType.PEOPLE, False, 30)
        car_station.add_car(car)
        
        self.assertEqual(car_station.queue.size(), 1)


class TestSemaphore(unittest.TestCase):
    def test_semaphore_stations(self):
        semaphore = Semaphore()
        semaphore.create_stations()
        self.assertEqual(len(semaphore._stations), 4)


if __name__ == '__main__':
    unittest.main()