from Capability import Capability

# a mission: required capabilities + mission_tool_sequence
class Mission:
    def __init__(self, unique_id, name, required_capabilities, mission_tools_sequence):
        #invalid input
        if not isinstance(unique_id, str):
            raise TypeError("unique_id must be type of str.")
        if not isinstance(name, str):
            raise TypeError("name must be type of str.")
        if not isinstance(required_capabilities, list):
            raise TypeError("required_capabilities must be type of list.")
        for capability in required_capabilities:
            if not isinstance(capability, Capability):
                raise TypeError("every capability must be type of Capability.")
        if not isinstance(mission_tools_sequence, list):
            raise TypeError("mission_tools_sequence must be type of list.")
        for tool_name in mission_tools_sequence:
            if not isinstance(tool_name, str):
                raise TypeError("every tool must be type of str.")
        self.__unique_id = unique_id
        self.__name = name
        self.__required_capabilities = required_capabilities
        self.__mission_tools_sequence = mission_tools_sequence

    def get_unique_id(self):
        return self.__unique_id

    def get_name(self):
        return self.__name

    # return copies to the mission's list
    def get_required_capabilities(self):
        return list(self.__required_capabilities)

    def get_mission_tools_sequence(self):
        return list(self.__mission_tools_sequence)

    #two missions are the same mission if they share the same unique id
    def __eq__(self, other):
        if not isinstance(other, Mission):
            raise TypeError(f"other must be type of a Mission")
        return self.__unique_id == other.get_unique_id()
