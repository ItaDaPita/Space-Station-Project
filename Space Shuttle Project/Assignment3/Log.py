from ToolReport import ToolReport
from MissionReport import MissionReport
from ISorter import ISorter

# Append-only list of reports
class Log:
    def __init__(self):
        self.__logs = []

    def get_logs(self):
        return list(self.__logs)

    def get_by_timestamp(self, start_time, end_time):
        for value in (start_time, end_time):
            if isinstance(value, bool) or not isinstance(value, (int, float)):
                raise TypeError("start_time and end_time must be type of float")
        result = []
        for report in self.__logs:
            if start_time <= report.get_timestamp() <= end_time:
                result.append(report)
        return result

    def filter_by_name(self, name):
        if not isinstance(name, str):
            raise TypeError("name must be type of str")
        result = []
        for report in self.__logs:
            if report.get_name() == name:
                result.append(report)
        return result

    def get_sorted_by_criterion(self, criterion):
        if not isinstance(criterion, ISorter):
            raise TypeError("criterion must be type of ISorter")
        return criterion.sort(list(self.__logs))

    def __add__(self, other):
        if not isinstance(other, (ToolReport,MissionReport)):
            raise TypeError("other must be a ToolReport or a MissionReport")
        self.__logs.append(other)
        return self

# a log that accepts tool report only
class ToolsLog(Log):
    def __add__(self, other):
        if not isinstance(other, ToolReport):
            raise TypeError("Other must be type of ToolReport")
        return super().__add__(other)

# a log that accepts mission report only
class MissionsLog(Log):
    def __add__(self, other):
        if not isinstance(other, MissionReport):
            raise TypeError("Other must be type of MissionReport")
        return super().__add__(other)
