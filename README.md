# Location Finder

A professional Python library for geocoding, mapping, and route finding using geospatial APIs and mapping tools.

## Overview

Location Finder provides a clean, modular approach to:
- **Geocoding** - Convert addresses to coordinates and vice versa
- **Mapping** - Create interactive maps with markers and visualizations
- **Routing** - Find optimal and alternative routes between locations
- **Network Analysis** - Analyze road networks and path options

## Project Structure

```
Location_finder/
├── src/location_finder/           # Main package
│   ├── __init__.py
│   ├── geocoding.py              # Address/coordinate conversion
│   ├── mapping.py                # Interactive map creation
│   └── routing.py                # Route finding and analysis
├── examples/                      # Usage examples
│   ├── basic_geocoding.py
│   ├── map_visualization.py
│   └── route_finding.py
├── tests/                         # Unit tests
│   ├── test_geocoding.py
│   └── test_mapping.py
├── notebooks/                     # Jupyter notebooks
├── requirements.txt
├── setup.py
├── .gitignore
└── README.md
```

## Installation

### Option 1: From Source

```bash
git clone https://github.com/yourusername/location-finder.git
cd location-finder
pip install -e .
```

### Option 2: Install Dependencies Only

```bash
pip install -r requirements.txt
```

## Quick Start

### Geocoding

```python
from src.location_finder.geocoding import GeocodeService

geocoder = GeocodeService()

# Geocode an address
result = geocoder.geocode_address("Taj Mahal, Agra, India")
print(f"Latitude: {result['latitude']}, Longitude: {result['longitude']}")

# Get just coordinates
coords = geocoder.get_coordinates("Taj Mahal, Agra, India")

# Reverse geocoding
address = geocoder.reverse_geocode(27.1751, 78.0421)
```

### Mapping

```python
from src.location_finder.mapping import MapService

# Create a map
map_service = MapService(center=(28.6139, 77.2090), zoom_start=12)

# Add markers
map_service.add_marker(
    latitude=28.6139,
    longitude=77.2090,
    popup="Delhi",
    color="red"
)

# Save map
map_service.save_map("my_map.html")
```

### Route Finding

```python
from src.location_finder.routing import RoutingService

router = RoutingService()

# Setup route
router.setup_route(
    source="Connaught Place, Delhi, India",
    destination="New Delhi Railway Station, Delhi, India",
    network_type="drive"
)

# Find shortest path
path = router.find_single_path()

# Find alternative paths
paths = router.find_multiple_paths(max_paths=3)

# Visualize
router.visualize_paths(paths)
```

## Running the Project

### Prerequisites

Ensure you have Python 3.8+ installed and the virtual environment activated.

```bash
# Install dependencies
pip install -r requirements.txt

# Or install the package in development mode
pip install -e .
```

### Running Examples

All examples are standalone scripts in the `examples/` directory:

#### 1. Basic Geocoding Example
```bash
python examples/basic_geocoding.py
```

**What it does:**
- Geocodes a single address (Railway Station Varanasi)
- Gets coordinates for a location (Taj Mahal)
- Performs reverse geocoding (converts coordinates back to address)

**Output:**
- Console output showing addresses, latitude, and longitude

#### 2. Map Visualization Example
```bash
python examples/map_visualization.py
```

**What it does:**
- Creates a map with a single marker
- Creates a map with source and destination markers
- Creates a map with multiple famous Indian landmarks

**Output:**
- `example_single_marker.html` - Map with single marker
- `example_source_destination.html` - Source and destination map
- `example_multiple_markers.html` - Map with 3 locations

Open the HTML files in your web browser to view the interactive maps.

#### 3. Route Finding Example
```bash
python examples/route_finding.py
```

**What it does:**
- Sets up a route between two locations in Delhi
- Finds the shortest path between locations
- Finds multiple alternative routes
- Calculates distances for each route
- Saves route visualizations as HTML maps

**Output:**
```
Route Finding Example
============================================================

Finding routes from:
  Connaught Place, Delhi, India
to:
  New Delhi Railway Station, Delhi, India

============================================================
Finding Single Shortest Path...
============================================================
✓ Path found with 245 nodes
  Distance: 15.42 km
✓ Path saved to example_route_shortest.html

============================================================
Finding Multiple Alternative Paths...
============================================================
Path 1: 245 nodes, Distance: 15.42 km
Path 2: 267 nodes, Distance: 16.89 km
Path 3: 278 nodes, Distance: 17.45 km
✓ Path saved to example_route_alternative.html
```

### Running Tests

#### Run All Tests
```bash
python -m pytest tests/ -v
```

#### Run Specific Test Module
```bash
# Test geocoding functionality
python -m pytest tests/test_geocoding.py -v

# Test mapping functionality
python -m pytest tests/test_mapping.py -v
```

#### Run with Coverage Report
```bash
python -m pytest tests/ --cov=src/location_finder --cov-report=html
```

#### Using unittest (Alternative)
```bash
python -m unittest discover -s tests -p "test_*.py" -v
```

### Running as a Python Module

You can use the location_finder package in your own Python scripts:

```python
# Import the services
from src.location_finder.geocoding import GeocodeService
from src.location_finder.mapping import MapService
from src.location_finder.routing import RoutingService

# Use in your code
geocoder = GeocodeService()
result = geocoder.geocode_address("Taj Mahal, Agra, India")
print(result)
```

### Interactive Jupyter Notebook

For interactive exploration, add notebooks to the `notebooks/` folder:

```bash
# Install Jupyter (if not already installed)
pip install jupyter

# Start Jupyter notebook
jupyter notebook notebooks/
```

Then create a `.ipynb` file and use the location_finder package interactively.

### Troubleshooting

**Issue: ModuleNotFoundError when running examples**
```bash
# Make sure you're in the project root directory
cd c:\Users\krsur\Desktop\Python\Virtual\Git Projects\Location_finder

# Install in development mode
pip install -e .
```

**Issue: Nominatim timeout errors**
- Add delays between requests (Nominatim has rate limits)
- Check your internet connection

**Issue: Route finding is slow**
- Reduce the `distance` parameter in `setup_route()` to use smaller area
- Use smaller `cutoff` parameter in `find_multiple_paths()`

**Issue: Memory errors with large road networks**
- Reduce the search distance
- Use a smaller city/region instead of large areas

## Features

### GeocodeService
- `geocode_address(address)` - Convert address to coordinates
- `get_coordinates(address)` - Get lat/lon for an address
- `reverse_geocode(lat, lon)` - Convert coordinates to address

### MapService
- `add_marker()` - Add single marker to map
- `add_multiple_markers()` - Add multiple markers
- `add_source_destination()` - Add source and destination markers
- `save_map()` - Export map to HTML file

### RoutingService
- `setup_route()` - Initialize route between locations
- `find_single_path()` - Find shortest path
- `find_multiple_paths()` - Find alternative routes
- `visualize_paths()` - Create interactive route maps
- `get_path_distance()` - Calculate path distance

## Dependencies

- **folium** - Interactive mapping
- **geopy** - Geocoding services (Nominatim)
- **geocoder** - Alternative geocoding library
- **osmnx** - OpenStreetMap network data
- **networkx** - Graph algorithms and analysis

## Examples

Run any of the example scripts:

```bash
python examples/basic_geocoding.py
python examples/map_visualization.py
python examples/route_finding.py
```

## Testing

Run the test suite:

```bash
python -m pytest tests/
```

Or run specific tests:

```bash
python -m unittest tests.test_geocoding
python -m unittest tests.test_mapping
```

## Performance Notes

- **Geocoding** - Nominatim requests are rate-limited; add delays between requests in production
- **Route Finding** - Downloading large road networks can be memory-intensive
- **Path Finding** - Finding all simple paths is exponentially complex; use `cutoff` parameter to limit
- **Map Visualization** - Large graphs may produce slow HTML files; consider sampling nodes

## API Reference

For detailed API documentation, see the docstrings in each module:
- [GeocodeService](src/location_finder/geocoding.py)
- [MapService](src/location_finder/mapping.py)
- [RoutingService](src/location_finder/routing.py)

## Contributing

Contributions welcome! Please:
1. Fork the repository
2. Create a feature branch
3. Write tests for new functionality
4. Submit a pull request

## License

MIT License - see LICENSE file for details

## Future Roadmap

- [ ] Multi-mode routing (walk, bike, transit)
- [ ] Route optimization algorithms
- [ ] Caching for API requests
- [ ] Web UI for interactive exploration
- [ ] Support for multiple routing engines
- [ ] Performance optimizations for large networks

---

Created as part of geospatial data analysis and location services learning project.
