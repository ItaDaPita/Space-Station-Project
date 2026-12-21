from Capability import Capability
from Tool import Tool
from Exceptions import DrillBrokenError

# drill tool that is drilling and cost energy twice the size of him
class Drill(Tool):
    def __init__(self, name="Drill", drill_size=2, number_of_drills=5):
        # invalid inputs
        if not isinstance(drill_size, int) or isinstance(drill_size, bool):
            raise TypeError("drill_size must be type of int.")
        if drill_size <= 0:
            raise ValueError("drill_size must be greater than 0.")
        if not isinstance(number_of_drills, int) or isinstance(number_of_drills, bool):
            raise TypeError("number_of_drills must be type of int")
        if number_of_drills <= 0:
            raise ValueError("number_of_drills must be greater than 0")
        # energy cost is twice the drill size
        super().__init__(name, energy_cost = drill_size * 2, capabilities=[Capability.DRILLING])
        self.__drill_size = drill_size
        self.__number_of_drills = number_of_drills
        self.__drills_used = 0


    def get_drill_size(self):
        return self.__drill_size

    def get_number_of_drills(self):
        return self.__number_of_drills

    def get_drills_used(self):
        return self.__drills_used

    # new bit
    def replace_drill_bit(self):
        self.__drills_used = 0

    def use(self):
        # bit is broken
        if self.__drills_used == self.__number_of_drills:
            raise DrillBrokenError(f"Drill bit broken. {self.__drills_used}/{self.__number_of_drills} Used. Please replace the drill bit before drilling again.")
        self.__drills_used += 1
        return super().use()
