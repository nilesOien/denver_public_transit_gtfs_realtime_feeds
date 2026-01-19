#!/usr/bin/env python

# Do the imports.
from google.transit import gtfs_realtime_pb2
import requests
import argparse
import pprint
from jsonFileToDict import jsonFileToDict

# Small function to see if a stop is anything we'd be interested in.
# Returns either None (not interested in this station) or
# the station dict.
def is_station_wanted(stationID, listOfStationDicts):

    for stationDict in listOfStationDicts :
        if stationID in stationDict["stationIDs"] :
            return stationDict

    return None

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
parser.add_argument('--url', required=True, type=str, help='The RTD URL for trip updates, currently https://open-data.rtd-denver.com/files/gtfs-rt/rtd/TripUpdate.pb')
parser.add_argument('--routes', required=True, type=str, help='Comma separated list of routes of interest, try 205,BOLT,AB1,JUMP')
parser.add_argument('--stationFile', required=True, type=str, help='JSON formatted list of stations, see stations.json')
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

# Read the stations that are of interest
listOfStationDicts = jsonFileToDict(args.stationFile)

if listOfStationDicts is None :
    print("JSON parsing failed.")
    quit()

# The list we will append to.
tripUpdateList = []

# Mapping for direction_id enum to string.
direction_id_map = {
    0: "Outbound",
    1: "Inbound"
}

for entity in feed.entity:
    if entity.HasField('trip_update') :

        if not is_good_schedule_relationship(entity.trip_update.trip.schedule_relationship) :
            continue

        if not entity.trip_update.trip.route_id in wantedRoutes :
            continue

        for item in entity.trip_update.stop_time_update :
            if not is_good_schedule_relationship(item.schedule_relationship) :
                continue

            stationDict = is_station_wanted(item.stop_id, listOfStationDicts)
            if stationDict is None :
                continue
            
            d={}
            d['rte'] = entity.trip_update.trip.route_id
            d['dsc'] = stationDict['stationDescription']
            d['sid'] = item.stop_id
            d['dir'] = direction_id_map.get(entity.trip_update.trip.direction_id, "Unknown")
            d['atm'] = item.arrival.time
            d['slt'] = stationDict['stationLat']
            d['sln'] = stationDict['stationLon']

            tripUpdateList.append(d)

q={}
q['tripUpdateList'] = tripUpdateList

pprint.pprint(q)

quit()

