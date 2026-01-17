#!/bin/bash

# Dump Denver area bus information from the bus company's realtime feeds.
# We need to have wget and protoc installed with python bindings. On Arch linux, to do that :
# $ sudo pacman -S wget
# $ sudo pacman -S protobuf
# $ sudo pacman -S python-protobuf
#
# The feed URLs are listed in the file feed_urls.txt
#
# Niles Oien January 2026

# Get the gtfs proto file, if we do not have it.
if [ ! -f gtfs-realtime.proto ]
then
 wget https://gtfs.org/documentation/realtime/gtfs-realtime.proto
fi

# Compile the proto file, if we have not done that.
if [ ! -f gtfs_realtime_pb2.py ]
then
 protoc --python_out=. gtfs-realtime.proto --proto_path=.
fi

# Init a UV project, if that is not done.
if [ ! -f pyproject.toml ]
then
 uv init --name bus --description "Another one rides the bus" --bare .
 uv add -r requirements.in 
fi

# Read the realtime feed URLs in feed_urls.txt and dump them using
# our python program.
while read url
do

 echo ----------------- Dumping $url
 uv run ./gtfs_url_dump.py --url "$url"
 echo ----------------- Done with $url

done < feed_urls.txt

exit 0

