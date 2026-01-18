#!/usr/bin/env python

# Do the imports.
from google.transit import gtfs_realtime_pb2
import requests
import argparse
import pprint


# Small function to test the schedule_relationship enum
# Returns True if good, else false. You pass in the enum.
def is_good_schedule_relationship(sr) :

    if sr == gtfs_realtime_pb2.TripDescriptor.ScheduleRelationship.SCHEDULED :
        return True

    if sr == gtfs_realtime_pb2.TripDescriptor.ScheduleRelationship.UNSCHEDULED :
        return True

    if sr == gtfs_realtime_pb2.TripDescriptor.ScheduleRelationship.ADDED :
        return True

    return False

# Get the URL from the url argument.
parser = argparse.ArgumentParser(description='Get realtime transport data from RTD, reformat to JSON.')
parser.add_argument('--url', required=True, type=str, help='The RTD URL for vehicle positions, currently https://open-data.rtd-denver.com/files/gtfs-rt/rtd/VehiclePosition.pb')
parser.add_argument('--routes', required=True, type=str, help='Comma separated list of routes of interest, try 205,BOLT,AB1,JUMP')
args = parser.parse_args()

wantedRoutes = args.routes.split(',')

# Initialize a FeedMessage object
feed = gtfs_realtime_pb2.FeedMessage()

# Get the URL from the --url option on the command line.
url = args.url

# Fetch and parse the data
try:
    response = requests.get(url, timeout=10)
    response.raise_for_status() # Raise an exception for bad status codes
    feed.ParseFromString(response.content)

except requests.exceptions.RequestException as e:
    print(f"Error fetching data: {e}")
    exit()

# Iterate over the entities and print information
print(f"There are {len(feed.entity)} entities in the feed {args.url}")

# Add this map so that we can map occupancy status to something we can read.
occupancy_map = {
    0: "Empty",
    1: "Many seats available",
    2: "Few seats available",
    3: "Standing room only",
    4: "Crushed standing room only",
    5: "Full",
    6: "Not accepting passengers",
    7: "No data available",
    8: "Not boardable"
}

# Similar map for current_status
current_status_map = {
    0: "In Transit",
    1: "Stopped",
    2: "In Transit",
    3: "Arrived"
}

# And similar for direction_id
direction_id_map = {
    0: "Outbound",
    1: "Inbound"
}

# The list we will append to.
vehicleList = []

for entity in feed.entity:
    if entity.HasField('vehicle') :

        if not is_good_schedule_relationship(entity.vehicle.trip.schedule_relationship) :
            continue

        if not entity.vehicle.trip.route_id in wantedRoutes :
            continue

        d={}
        d['rte'] = entity.vehicle.trip.route_id
        d['lat'] = entity.vehicle.position.latitude
        d['lon'] = entity.vehicle.position.longitude
        d['hdg'] = entity.vehicle.position.bearing
        d['sts'] = current_status_map.get(entity.vehicle.current_status, "Unknown")
        d['tim'] = entity.vehicle.timestamp
        d['dir'] = direction_id_map.get(entity.vehicle.trip.direction_id, "Unknown")
        d['ocp'] = occupancy_map.get(entity.vehicle.occupancy_status, "Unknown")

        vehicleList.append(d)
q={}
q['vehicleList'] = vehicleList

pprint.pprint(q)

quit()

