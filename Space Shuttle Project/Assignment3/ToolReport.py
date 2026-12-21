import time
from Capability import Capability

# a log record that document
class ToolReport():
    def __init__(self, tool_name, capabilities, energy_cost):
        # invalud input
        if not isinstance(tool_name, str):
            raise TypeError("tool_name must be type of str.")
        if not isinstance(capabilities, list):
            raise TypeError("capabilities must be type of list.")
        if not isinstance(energy_cost, int) or isinstance(energy_cost, bool):
            raise TypeError("energy_cost must be type of int.")
        if energy_cost <= 0:
            raise ValueError("energy_cost must be greater than 0.")
        self.__tool_name = tool_name
        self.__capabilities = capabilities
        self.__energy_cost = energy_cost
        self.__timestamp = time.time()

    def get_tool_name(self):
        return self.__tool_name

    def get_capabilities(self):
        return self.__capabilities

    def get_energy_cost(self):
        return self.__energy_cost

    def get_timestamp(self):
        return self.__timestamp

    def get_name(self):
        return self.__tool_name

    def __eq__(self, other):
        if not isinstance(other, ToolReport):
            raise TypeError("other must be type of ToolReport")
        return (self.__tool_name == other.get_tool_name()
        and self.__capabilities == other.get_capabilities()
        and self.__energy_cost == other.get_energy_cost()
        and self.__timestamp == other.get_timestamp())
