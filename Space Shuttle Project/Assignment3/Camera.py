from Capability import Capability
from Tool import Tool
from Exceptions import ImagingMemoryError

# a camera, imaging tool that can imaging
class Camera(Tool):
    def __init__(self, name="Camera", energy_cost=3, memory_limit=10):
        # invalid input
        if not isinstance(memory_limit, int) or isinstance (memory_limit, bool):
            raise TypeError("memory_limit must be of type int.")
        if memory_limit <= 0:
            raise ValueError("memory_limit must be greater than 0.")
        super().__init__(name, energy_cost, capabilities=[Capability.IMAGING])
        self.__memory_limit = memory_limit
        self.__memory_used = 0

    def get_memory_limit(self):
        return self.__memory_limit

    # function that free the memory
    def get_memory_used(self):
        return self.__memory_used

    def clear_memory(self):
        self.__memory_used = 0

    def use(self):
        # camera full need a clean up
        if self.__memory_limit == self.__memory_used:
            raise ImagingMemoryError(f"Camera memory full. {self.get_memory_used()}/{self.__memory_limit} Used. Please clear memory before taking more images.")
        self.__memory_used += 1
        return super().use()
