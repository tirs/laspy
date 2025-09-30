#!/usr/bin/env python3
"""
LAS File Analyzer - A comprehensive tool for analyzing LiDAR point cloud data.

This module provides functionality to read LAS/LAZ files and extract detailed
information about point clouds including metadata, statistics, and header information.
"""

import laspy
import numpy as np
import sys
import os
from pathlib import Path

class LASAnalyzer:
    """Main class for LAS file analysis operations."""
    
    def __init__(self, file_path):
        """Initialize analyzer with LAS file path."""
        self.file_path = Path(file_path)
        self.las_data = None
        self.header = None
        
    def load_file(self):
        """Load LAS file into memory."""
        try:
            with laspy.open(self.file_path) as las_file:
                self.las_data = las_file.read()
                self.header = self.las_data.header
                print(f"Successfully loaded: {self.file_path.name}")
                return True
        except Exception as e:
            print(f"Error loading LAS file: {e}")
            return False
            
    def get_point_count(self):
        """Return total number of points in the point cloud."""
        return len(self.las_data.points) if self.las_data else 0
        
    def get_scale_values(self):
        """Return X, Y, Z scale factors from header."""
        if not self.header:
            return None
        return {
            'x_scale': self.header.x_scale,
            'y_scale': self.header.y_scale,
            'z_scale': self.header.z_scale
        }
        
    def get_offset_values(self):
        """Return X, Y, Z offset values from header."""
        if not self.header:
            return None
        return {
            'x_offset': self.header.x_offset,
            'y_offset': self.header.y_offset,
            'z_offset': self.header.z_offset
        }
        
    def get_point_statistics(self):
        """Calculate basic statistics for point coordinates."""
        if not self.las_data:
            return None
            
        stats = {}
        for coord in ['x', 'y', 'z']:
            values = getattr(self.las_data, coord)
            stats[coord] = {
                'min': np.min(values),
                'max': np.max(values),
                'mean': np.mean(values),
                'std': np.std(values)
            }
        return stats
        
    def print_summary(self):
        """Print comprehensive summary of LAS file information."""
        print(f"\n{'='*50}")
        print(f"LAS FILE ANALYSIS: {self.file_path.name}")
        print(f"{'='*50}")
        
        # Basic info
        print(f"Total point count: {self.get_point_count():,}")
        
        # Scale values
        scales = self.get_scale_values()
        if scales:
            print(f"Scale X: {scales['x_scale']}")
            print(f"Scale Y: {scales['y_scale']}")  
            print(f"Scale Z: {scales['z_scale']}")
            
        # Offset values
        offsets = self.get_offset_values()
        if offsets:
            print(f"Offset X: {offsets['x_offset']}")
            print(f"Offset Y: {offsets['y_offset']}")
            print(f"Offset Z: {offsets['z_offset']}")
            
        # Additional header info
        if self.header:
            print(f"LAS Version: {self.header.version}")
            print(f"Point Data Format: {self.header.point_data_format}")
            print(f"Creation Date: {self.header.creation_date}")
            
        # Point statistics
        stats = self.get_point_statistics()
        if stats:
            print(f"\nPoint Cloud Bounds:")
            for coord in ['x', 'y', 'z']:
                s = stats[coord]
                print(f"  {coord.upper()}: [{s['min']:.3f}, {s['max']:.3f}] "
                      f"(mean: {s['mean']:.3f}, std: {s['std']:.3f})")

def main():
    """Main function to run LAS file analysis."""
    las_file = "scan_20250927_105827_tilt-015_yaw300.las"
    
    if not os.path.exists(las_file):
        print(f"Error: File '{las_file}' not found")
        print(f"Current directory: {os.getcwd()}")
        sys.exit(1)
        
    # Initialize analyzer
    analyzer = LASAnalyzer(las_file)
    
    # Load and analyze file
    if analyzer.load_file():
        analyzer.print_summary()
    else:
        sys.exit(1)

if __name__ == "__main__":
    main()