# denver_public_transit_gtfs_realtime_feeds

Denver area realtime transit feeds read in Python.

We need to have wget and protoc installed with python bindings. Also, we need the uv Python package manager.

On Arch linux, to do those installs :
```
 $ sudo pacman -S wget
 $ sudo pacman -S protobuf
 $ sudo pacman -S python-protobuf
 $ sudo pacman -S uv
```
The feed URLs are listed in the file feed_urls.txt and the script to run is Runner.sh

