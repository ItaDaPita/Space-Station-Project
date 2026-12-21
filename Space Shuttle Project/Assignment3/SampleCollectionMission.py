from Mission import Mission
from Capability import Capability

# collecting and analysis sample
class SampleCollectionMission(Mission):
    def __init__(self, unique_id, mission_tools_sequence):
        super().__init__(unique_id, name="SampleCollectionMission", required_capabilities=[Capability.LIFTING, Capability.DRILLING, Capability.ANALYSIS],
        mission_tools_sequence=mission_tools_sequence)
