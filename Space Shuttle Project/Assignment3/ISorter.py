from abc import ABC, abstractmethod
from Mission import Mission
from ToolReport import ToolReport

# interface for a sorting algorithem
class ISorter(ABC):
    @abstractmethod
    def sort(self, list_of_items):
        pass

    def _sort_by(self, list_of_items, item_type, key):
        if not isinstance(list_of_items, list):
            raise TypeError("list_of_items must be of type List")
        for item in list_of_items:
            if not isinstance(item, item_type):
                raise TypeError(f"all items must be of type {item_type.__name__}")
        return sorted(list_of_items, key=key)

# sorts mission by name
class MissionSorterByName(ISorter):
    def sort(self, list_of_items):
        return self._sort_by(list_of_items, Mission, lambda m: m.get_name())

# sorts mission by unique id
class MissionSorterByID(ISorter):
    def sort(self, list_of_items):
        return self._sort_by(list_of_items, Mission, lambda m: m.get_unique_id())

# sorts by number of action
class MissionSorterByNumberOfActions(ISorter):
    def sort(self, list_of_items):
        return self._sort_by(list_of_items, Mission, lambda m: len(m.get_mission_tools_sequence()))

# sorts tools by tool report
class ToolsReportSortByName(ISorter):
    def sort(self, list_of_items):
        return self._sort_by(list_of_items, ToolReport, lambda r: r.get_tool_name())

# sorts tools by energy report
class ToolsReportSortByEnergyCost(ISorter):
    def sort(self, list_of_items):
        return self._sort_by(list_of_items, ToolReport, lambda r: r.get_energy_cost())
