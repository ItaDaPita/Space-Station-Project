from functools import total_ordering
from Capability import Capability
from Tool import Tool

# wheels: driving only, energy cost is 5 per speed unit
@total_ordering
class Wheels(Tool):
    def __init__(self, name="Wheels", max_distance=100, speed=10):
        # invalid input (before super, because speed is used there)
        if not isinstance(max_distance, int) or isinstance(max_distance, bool):
            raise TypeError("max_distance must be type of int.")
        if max_distance <= 0:
            raise ValueError("max_distance must be greater than 0.")
        if not isinstance(speed, int) or isinstance(speed, bool):
            raise TypeError("speed must be type of int.")
        if speed <= 0:
            raise ValueError("speed must be greater than 0.")
        # energy cost is 5 per speed unit
        super().__init__(name, speed * 5, [Capability.DRIVING])
        self.__max_distance = max_distance
        self.__speed = speed

    def get_max_distance(self):
        return self.__max_distance

    def get_speed(self):
        return self.__speed

    # wheels are compared maximun distance
    def __eq__(self, other):
        if not isinstance(other, Wheels):
            raise TypeError("other Must be type of Wheels")
        return self.__max_distance == other.get_max_distance()

    def __lt__(self, other):
        if not isinstance(other, Wheels):
            raise TypeError("Other must be Type of Wheels")
        return self.__max_distance < other.get_max_distance()

    def use(self):
        print(f"Wheels are driving at speed {self.__speed} for a maximum distance of {self.__max_distance}.")
        return super().use()
