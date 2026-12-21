from Capability import Capability
from ToolReport import ToolReport

# a general work tool installed on the rover
class Tool():
    def __init__(self, name, energy_cost, capabilities):
        # invalid input
        if not isinstance(name, str):
            raise TypeError("name must be type of str.")
        if not isinstance(energy_cost, int) or isinstance(energy_cost, bool):
            raise TypeError("energy_cost must be type of int.")
        if energy_cost <= 0:
            raise ValueError("energy_cost must be greater than 0.")
        if not isinstance(capabilities, list):
            raise TypeError("capabilities must be type of list.")
        for capability in capabilities:
            if not isinstance(capability, Capability):
                raise TypeError("every capability must be type of Capability.")
        self.__name = name
        self.__energy_cost = energy_cost
        self.__capabilities = capabilities

    def get_name(self):
        return self.__name

    def get_energy_cost(self):
        return self.__energy_cost

    # return a copy to the tool's capabilities
    def get_capabilities(self):
        return list(self.__capabilities)

    # using tool that gives a report
    def use(self):
        return ToolReport(self.__name, self.__capabilities, self.__energy_cost)

    def __repr__(self):
        return f"ToolName: {self.__name}, EnergyCost: {self.__energy_cost}, Capability: {self.__capabilities}"
