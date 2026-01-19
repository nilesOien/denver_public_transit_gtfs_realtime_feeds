#!/bin/bash

uv run ./gtfs_trip_update.py --routes 205,BOLT --url https://open-data.rtd-denver.com/files/gtfs-rt/rtd/TripUpdate.pb --stationFile stations.json

exit 0

