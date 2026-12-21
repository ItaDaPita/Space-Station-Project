# base class for errors
class ToolError(Exception):
    def fix_tool(self, tool):
        raise NotImplementedError("Subclass must implement fix_tool")

# raise when memory camera is full
class ImagingMemoryError(ToolError):
    def fix_tool(self, tool):
        tool.clear_memory()

# raise when the drill is broken
class DrillBrokenError(ToolError):
    def fix_tool(self, tool):
        tool.replace_drill_bit()

# base class for error that the rover raises
class MissionExecutionError(Exception):
    def handle(self, rover):
        raise NotImplementedError("Subclass must implement handle")

    def _remove_failed_mission(self, rover):
        rover.remove_mission(rover.get_last_executed_mission())

# the rover dont have the capability for the mission
class MissionCapabilityError(MissionExecutionError):
    def handle(self, rover):
        self._remove_failed_mission(rover)

# the rover is missing a tool for the mission
class MissionMissingToolError(MissionExecutionError):
    def handle(self, rover):
        self._remove_failed_mission(rover)

# not enough energy for the mission
class MissionBatteryError(MissionExecutionError):
    def handle(self, rover):
        rover.charge_energy(20)

# the rover has no mission to do
class RoverNoMissionsError(Exception):
    def __init__(self, message="No missions to execute."):
        super().__init__(message)

# there is not rover
class ShuttleMissingRoverError(Exception):
    pass
