from enum import Enum

# All the capabilities of the tools
class Capability(Enum):
    LIFTING = "LIFTING"
    ANALYSIS = "ANALYSIS"
    IMAGING = "IMAGING"
    DRILLING = "DRILLING"
    DRIVING = "DRIVING"
    SCANNING = "SCANNING"
