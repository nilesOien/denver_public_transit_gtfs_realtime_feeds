#!/bin/bash

# Delete files generated as part of running the program.
# Roughly analagous to .gitignore

rm -f gtfs-realtime.proto
rm -f gtfs_realtime_pb2.py
rm -f pyproject.toml
rm -rf .venv
rm -f uv.lock
rm -rf __pycache__

exit 0

