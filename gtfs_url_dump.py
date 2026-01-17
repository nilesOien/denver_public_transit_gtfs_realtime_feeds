#!/usr/bin/env python

# Do the imports.
from google.transit import gtfs_realtime_pb2
import requests
import argparse

# Get the URL from the url argument.
parser = argparse.ArgumentParser(description='Dump realtime transport data from RTD.')
parser.add_argument('--url', required=True, type=str, help='The RTD URL to dump.')
args = parser.parse_args()

# 1. Initialize a FeedMessage object
feed = gtfs_realtime_pb2.FeedMessage()

# 2. Define the URL or local file path
# Example URL for a live feed (replace with your source):
url = args.url
# Example for a local file:
# file_path = 'your_local_file.pb'

# 3. Fetch and parse the data
try:
    # --- For a URL (live data) ---
    response = requests.get(url, timeout=10)
    response.raise_for_status() # Raise an exception for bad status codes
    feed.ParseFromString(response.content)

    # --- For a local file ---
    # with open(file_path, 'rb') as f:
    #     feed.ParseFromString(f.read())

except requests.exceptions.RequestException as e:
    print(f"Error fetching data: {e}")
    exit()
except IOError as e:
    print(f"Error reading file: {e}")
    exit()


# 4. Iterate over the entities and print information
print(f"There are {len(feed.entity)} entities in the feed {args.url}")

for entity in feed.entity:
    # Print different types of data based on what the entity contains
    if entity.HasField('trip_update'):
        print("\n--- Trip Update ---")
        print(f"Entity ID: {entity.id}")
        print(f"Trip ID: {entity.trip_update.trip.trip_id}")
        print(f"Route ID: {entity.trip_update.trip.route_id}")
        for stop_time_update in entity.trip_update.stop_time_update:
            print(f"  Stop ID: {stop_time_update.stop_id}, Arrival time (Unix): {stop_time_update.arrival.time}")

    elif entity.HasField('vehicle'):
        print("\n--- Vehicle Position ---")
        print(f"Entity ID: {entity.id}")
        print(f"Latitude: {entity.vehicle.position.latitude}")
        print(f"Longitude: {entity.vehicle.position.longitude}")

    elif entity.HasField('alert'):
        print("\n--- Service Alert ---")
        print(f"Entity ID: {entity.id}")
        # Process alert details as needed
        print(entity.alert.header_text.translation[0].text)


