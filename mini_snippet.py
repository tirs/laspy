#!/usr/bin/env python3
"""Mini snippet: Read LAS file and print point count + header scale/offset values."""
import laspy
import sys
import os

def read_las_info(las_file_path):
    try:
        with laspy.open(las_file_path) as las_file:
            las = las_file.read()
            print(f"Total point count: {len(las.points)}")
            print(f"Scale X: {las.header.x_scale}")
            print(f"Scale Y: {las.header.y_scale}")
            print(f"Scale Z: {las.header.z_scale}")
            print(f"Offset X: {las.header.x_offset}")
            print(f"Offset Y: {las.header.y_offset}")
            print(f"Offset Z: {las.header.z_offset}")
    except Exception as e:
        print(f"Error reading LAS file: {e}")
        sys.exit(1)

if __name__ == "__main__":
    las_file = "scan_20250927_105827_tilt-015_yaw300.las"
    if os.path.exists(las_file):
        read_las_info(las_file)
    else:
        print(f"File {las_file} not found")