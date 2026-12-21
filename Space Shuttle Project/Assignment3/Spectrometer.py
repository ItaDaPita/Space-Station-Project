from Capability import Capability
from Tool import Tool

# spectrometer a tool that can scan and analysis cost 5 energy
class Spectrometer(Tool):
    def __init__(self, name="Spectrometer", number_of_channels=3):
        # invalid input
        if not isinstance(number_of_channels, int) or isinstance(number_of_channels, bool):
            raise TypeError("number_of_channels must be type of int")
        if number_of_channels <= 0:
            raise ValueError("number_of_channels must be greater than 0")
        #energy cost 5 per number of channels
        super().__init__(name, energy_cost=5 * number_of_channels, capabilities=[Capability.SCANNING, Capability.ANALYSIS])
        self.__number_of_channels = number_of_channels

    def get_number_of_channels(self):
        return self.__number_of_channels

    def use(self):
        print(f"Spectrometer with {self.__number_of_channels} channels is being used.")
        return super().use()
