import json
from enum import Enum
from dataclasses import dataclass
from typing import Dict, Any


class CarType(Enum):
    ELECTRIC = "ELECTRIC"
    GAS = "GAS"


class PassengerType(Enum):
    PEOPLE = "PEOPLE"
    ROBOTS = "ROBOTS"


@dataclass
class Car:
    id: int
    type: CarType
    passengers: PassengerType
    is_dining: bool
    consumption: int
    
    @classmethod
    def from_json(cls, json_str: str) -> 'Car':
        data = json.loads(json_str)
        return cls(
            id=data['id'],
            type=CarType(data['type']),
            passengers=PassengerType(data['passengers']),
            is_dining=data['isDining'],
            consumption=data['consumption']
        )
    
    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'Car':
        return cls(
            id=data['id'],
            type=CarType(data['type']),
            passengers=PassengerType(data['passengers']),
            is_dining=data['isDining'],
            consumption=data['consumption']
        )