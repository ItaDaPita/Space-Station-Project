import time
from RoboticArm import RoboticArm
from Drill import Drill
from Spectrometer import Spectrometer
from Rover import Rover
from Shuttle import Shuttle
from SampleCollectionMission import SampleCollectionMission

arm = RoboticArm(name='arm')
drill = Drill(name='drill')
spectrometer = Spectrometer(name='spectrometer')
mars_rover = Rover(rover_id="1", energy=250, tools=[arm, drill, spectrometer])
shuttle = Shuttle(shuttle_name="Galileo")
shuttle.set_rover(mars_rover)
mission = SampleCollectionMission(unique_id="Mission-081",
    mission_tools_sequence=["arm", "arm", "drill", "drill", "drill", "spectrometer"])
shuttle.add_mission(mission)
shuttle.start_executing_mission()
for report in shuttle.get_rover().get_missions_log().get_logs():
    print(report.get_mission_id(), report.get_mission_name(), report.get_success())
