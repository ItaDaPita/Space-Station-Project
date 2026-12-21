from Rover import Rover
from ISorter import ISorter
from Exceptions import ShuttleMissingRoverError, MissionExecutionError

# the Shuttle is sending mission to the rover
class Shuttle:
    def __init__(self, shuttle_name):
        if not isinstance(shuttle_name, str):
            raise TypeError("shuttle_name must be type of str.")
        self.__shuttle_name = shuttle_name
        self.__rover = None

    def get_shuttle_name(self):
        return self.__shuttle_name

    def get_rover(self):
        return self.__rover

    def set_rover(self, rover):
        if not isinstance(rover, Rover):
            raise TypeError("object must be type of Rover")
        self.__rover = rover

    def set_ranking_function(self, ranking_function):
        if not isinstance(ranking_function, ISorter):
            raise TypeError("ranking_function must be type of ISorter")
        elif self.__rover is None:
            raise ShuttleMissingRoverError()
        self.__rover.set_missions_ranking(ranking_function)

    def add_mission(self, mission):
        # no rover
        if self.__rover is None:
            raise ShuttleMissingRoverError()
        self.__rover.add_mission(mission)

    def start_executing_mission(self):
        if self.__rover is None:
            raise ShuttleMissingRoverError()
        try:
            self.__rover.start_mission()
        except MissionExecutionError as e:
            e.handle(self.__rover)
