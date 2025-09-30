# LAS File Reader with laspy

Python tools for reading and analyzing LAS (LiDAR) point cloud files using the laspy library.

## Project Structure

```
├── las_analyzer.py          # Comprehensive LAS analysis tool
├── mini_snippet.py          # Simple 24-line LAS reader
├── read_las_file.py         # Basic LAS file reader
├── requirements.txt         # Python dependencies
└── README.md               # This file
```

## Features

- **Full Analysis**: Complete LAS file metadata extraction and point cloud statistics
- **Mini Snippet**: Lightweight reader for basic point count and header info
- **Header Information**: Scale factors, offset values, and LAS version details
- **Point Statistics**: Coordinate bounds, means, and standard deviations
- **Error Handling**: Robust file loading with comprehensive error reporting

## Installation

```bash
pip install -r requirements.txt
```

Or install individually:
```bash
pip install laspy numpy
```

## Usage

### Comprehensive Analysis
```bash
python las_analyzer.py
```

### Quick Header Info
```bash
python mini_snippet.py
```

## Example Output

```
==================================================
LAS FILE ANALYSIS: scan_20250927_105827_tilt-015_yaw300.las
==================================================
Total point count: 876,000
Scale X: 0.001
Scale Y: 0.001
Scale Z: 0.001
Offset X: 0.0
Offset Y: 0.0
Offset Z: 0.0
LAS Version: 1.2
Point Data Format: 3
Creation Date: 2025-09-27

Point Cloud Bounds:
  X: [min, max] (mean: value, std: value)
  Y: [min, max] (mean: value, std: value)
  Z: [min, max] (mean: value, std: value)
```

## Requirements

- Python 3.7+
- laspy >= 2.6.0
- numpy >= 1.21.0

## License

MIT License