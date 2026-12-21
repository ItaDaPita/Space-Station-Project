from Mission import Mission
from Capability import Capability

# mapping the terrain
class TerrainMappingMission(Mission):
    def __init__(self, unique_id, mission_tools_sequence):
        super().__init__(unique_id, name="TerrainMappingMission",
        required_capabilities=[Capability.SCANNING, Capability.IMAGING, Capability.ANALYSIS], mission_tools_sequence=mission_tools_sequence)
