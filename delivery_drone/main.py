from connect_cube import connect_vehicle
from takeoff import arm_and_takeoff
from receive_target import get_target
from goto_target import fly_to
from payload_drop import drop_all_packets

print("Delivery drone started")

vehicle = connect_vehicle()
lat, lon = get_target()

arm_and_takeoff(vehicle, 10)
fly_to(vehicle, lat, lon)
drop_all_packets(vehicle)

print("Mission complete")
if vehicle is not None:
	try:
		vehicle.close()
	except Exception as e:
		print(f"Warning closing vehicle: {e}")
