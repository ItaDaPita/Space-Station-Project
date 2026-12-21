from Mission import Mission
from Capability import Capability

# repair the broken Thing
class RepairMission(Mission):
    def __init__(self, unique_id, mission_tools_sequence):
        super().__init__(unique_id, name="RepairMission", required_capabilities=[Capability.DRIVING, Capability.LIFTING, Capability.ANALYSIS],
        mission_tools_sequence=mission_tools_sequence)
