#!/bin/bash

uv run ./gtfs_vehicle_position.py --url https://open-data.rtd-denver.com/files/gtfs-rt/rtd/VehiclePosition.pb --routes 205,BOLT

exit 0

