from Log import MissionsLog, ToolsLog
from Mission import Mission
from ISorter import ISorter
from Tool import Tool
from MissionReport import MissionReport
from Exceptions import (ToolError, RoverNoMissionsError,MissionCapabilityError
,MissionMissingToolError,MissionExecutionError,MissionBatteryError)


#the rover is executing mission
class Rover:
    def __init__(self, rover_id, energy, tools):
        # invalid input
        if not isinstance(rover_id, str):
            raise TypeError("rover_id must be type of str.")
        if not isinstance(energy, int) or isinstance(energy, bool):
            raise TypeError("energy must be type of int.")
        if energy <= 0:
            raise ValueError("energy must be greater than 0.")
        if not isinstance(tools, list):
            raise TypeError("tools must be type of list.")
        for tool in tools:
            if not isinstance(tool, Tool):
                raise TypeError("every tool must be type of Tool.")

        self.__rover_id = rover_id
        self.__energy = energy
        self.__tools = tools
        self.__missions = []
        self.__missions_log = MissionsLog()
        self.__tools_log = ToolsLog()
        self.__ranking_function = None
        self.__last_executed_mission = None

    def get_rover_id(self):
        return self.__rover_id

    def get_energy(self):
        return self.__energy

    def get_tools(self):
        return list(self.__tools)

    def get_missions(self):
        return list(self.__missions)

    def get_missions_log(self):
        return self.__missions_log

    def get_tools_log(self):
        return self.__tools_log

    def get_ranking_function(self):
        return self.__ranking_function

    def get_last_executed_mission(self):
        return self.__last_executed_mission

    def charge_energy(self, amount):
        if not isinstance(amount, int) or isinstance(amount, bool):
            raise TypeError("amount must be type of int.")
        elif amount < 1:
            raise ValueError("amount must be greater than 0.")
        self.__energy += amount

    def add_mission(self, mission):
        if not isinstance(mission, Mission):
            raise TypeError("mission must be type of a Mission.")
        self.__missions.append(mission)

    def remove_mission(self, mission):
        if not isinstance(mission, Mission):
            raise TypeError("mission must be type of a Mission.")
        elif mission not in self.__missions:
            raise ValueError("mission must be in rover's Missions.")
        self.__missions.remove(mission)

    def set_missions_ranking(self, ranking_function):
        if not isinstance(ranking_function, ISorter):
            raise TypeError("ranking_function must be type of ISorter.")
        self.__ranking_function = ranking_function

    def start_mission(self):
        if self.__ranking_function is not None:
            self.__missions = self.__ranking_function.sort(self.__missions)
        if len(self.__missions) == 0:
            raise RoverNoMissionsError()
        mission = self.__missions[0]
        self.__last_executed_mission = mission

        rover_capability = []
        for tool in self.__tools:
            rover_capability.extend(tool.get_capabilities())

        for capability in mission.get_required_capabilities():
            if capability not in rover_capability:
                raise MissionCapabilityError()

        rover_tool = []
        for tool in self.__tools:
            rover_tool.append(tool.get_name())

        for name in mission.get_mission_tools_sequence():
            if name not in rover_tool:
                raise MissionMissingToolError()

        total_energy = 0
        for name in mission.get_mission_tools_sequence():
            for tool in self.__tools:
                if tool.get_name() == name:
                    total_energy += tool.get_energy_cost()
        if total_energy > self.__energy:
            raise MissionBatteryError()

        for index, name in enumerate(mission.get_mission_tools_sequence()):
            for tool in self.__tools:
                if tool.get_name() == name:
                    current_tool = tool

            try:
                report = current_tool.use()
                self.__tools_log += report
                self.__energy -= current_tool.get_energy_cost()
            except ToolError as e:
                e.fix_tool(current_tool)
                self.__missions_log += MissionReport(mission.get_unique_id(),
                mission.get_name(), False, current_tool.get_name(), index, e)
                return
        self.__missions_log += MissionReport(mission.get_unique_id(), mission.get_name(), True)
        self.remove_mission(mission)
