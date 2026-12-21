import time

# a log record that document
class MissionReport:
    # invalid input
    def __init__(self, mission_id, mission_name, success, failed_tool=None, action_number=None, error=None):
        if not isinstance(mission_id, str):
            raise TypeError("mission_id must be type of str.")
        if not isinstance(mission_name, str):
            raise TypeError("mission_name must be type of str.")
        if not isinstance(success, bool):
            raise TypeError("success must be type of bool.")
        if failed_tool is not None and not isinstance(failed_tool, str):
            raise TypeError("failed_tool must be type of str or None.")
        if action_number is not None:
            if not isinstance(action_number, int) or isinstance(action_number, bool):
                raise TypeError("action_number must be type of int.")
            if action_number < 0:
                raise ValueError("action_number must be 0 or greater.")
        if error is not None and not isinstance(error, Exception):
            raise TypeError("error must be type of Exception or None.")
        self.__mission_id = mission_id
        self.__mission_name = mission_name
        self.__success = success
        self.__failed_tool = failed_tool
        self.__action_number = action_number
        self.__error = error
        self.__timestamp = time.time()

    def get_mission_id(self):
        return self.__mission_id

    def get_mission_name(self):
        return self.__mission_name

    def get_success(self):
        return self.__success

    def get_failed_tool(self):
        return self.__failed_tool

    def get_action_number(self):
        return self.__action_number

    def get_error(self):
        return self.__error

    def get_timestamp(self):
        return self.__timestamp

    def get_name(self):
        return self.__mission_name

    def __eq__(self, other):
        if not isinstance(other, MissionReport):
            raise TypeError(f"Other must be type of MissionReport")
        return (self.__mission_id == other.get_mission_id()
        and self.__mission_name == other.get_mission_name()
        and self.__success == other.get_success()
        and self.__failed_tool == other.get_failed_tool()
        and self.__action_number == other.get_action_number()
        and self.__error == other.get_error()
        and self.__timestamp == other.get_timestamp())
