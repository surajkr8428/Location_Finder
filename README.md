# Location Finder

A Python project for finding locations, mapping coordinates, and discovering route paths using geospatial libraries.

## Overview

This project uses geospatial APIs and mapping libraries to:
- Geocode addresses and retrieve latitude/longitude coordinates
- Visualize locations on interactive maps
- Find and analyze route paths between source and destination points
- Handle location-based queries and data processing

## Project Structure

The project contains several implementation versions:

- **map.py** - Basic location geocoding using Nominatim and geopy
- **map1.1.py** - Enhanced version with additional features
- **map1.2.py** - Further improvements and refinements
- **map1.2.ipynb** - Jupyter notebook version for interactive exploration
- **mapOOPs1.3.py** - Object-oriented implementation with Source, Destination, and Display_Map classes
- **map_path1.4.py** - Advanced routing using OSMnx and NetworkX to find multiple paths between locations

## Features

### Basic Location Services
- Geocode location names to coordinates using Nominatim
- Retrieve address information from coordinates
- Get latitude and longitude for any location

### Interactive Mapping
- Create interactive maps with Folium
- Display multiple locations on maps
- Visualize routes and paths

### Advanced Routing
- Find routes between source and destination using OpenStreetMap data
- Discover multiple alternative paths
- Support for different routing modes (driving, walking, etc.)
- Network analysis with NetworkX

## Dependencies

Install the required packages:

```bash
pip install folium geocoder geopy osmnx networkx
```

### Main Libraries Used
- **folium** - Interactive mapping
- **geopy** - Geocoding and location services
- **geocoder** - Alternative geocoding library
- **osmnx** - OpenStreetMap network analysis
- **networkx** - Graph and network analysis

## Usage

### Basic Location Lookup
```python
from geopy.geocoders import Nominatim

loc = Nominatim(user_agent="location_finder")
getLoc = loc.geocode("Railway Station Varanasi")
print(getLoc.address)
print(f"Latitude: {getLoc.latitude}, Longitude: {getLoc.longitude}")
```

### Finding Multiple Route Paths
```python
import osmnx as ox
import networkx as nx

source = "Connaught Place, Delhi, India"
destination = "Andheri, Mumbai, India"

source_point = ox.geocode(source)
destination_point = ox.geocode(destination)

# Download road network
G = ox.graph_from_point(source_point, dist=100000, network_type='drive')

# Find nearest nodes and paths
orig_node = ox.distance.nearest_nodes(G, source_point[1], source_point[0])
dest_node = ox.distance.nearest_nodes(G, destination_point[1], destination_point[0])

all_paths = list(nx.all_simple_paths(G, source=orig_node, target=dest_node, cutoff=15))
```

## Getting Started

1. Clone or download this repository
2. Install required dependencies using `pip install -r requirements.txt` (if available)
3. Run any of the Python scripts or notebook files
4. For interactive exploration, use the Jupyter notebook version (map1.2.ipynb)

## Notes

- The OOP version (mapOOPs1.3.py) provides a class-based structure for better organization
- Route finding is computationally intensive; adjust buffer/cutoff parameters for performance
- Nominatim requires a user-agent header for API requests
- Generated map visualizations are saved as HTML files for viewing in browsers

## Future Enhancements

- Add more advanced routing algorithms (A*, Dijkstra optimization)
- Implement route optimization features
- Add support for multiple transportation modes
- Create a web interface for location searching and path finding
- Implement caching for API requests

---

Created as part of geospatial data analysis and location services learning project.
