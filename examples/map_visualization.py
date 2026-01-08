"""
Example: Creating and visualizing maps with markers
"""

from src.location_finder.mapping import MapService
from src.location_finder.geocoding import GeocodeService


def main():
    geocoder = GeocodeService()
    
    # Example 1: Simple map with single marker
    print("=" * 50)
    print("Example 1: Map with Single Marker")
    print("=" * 50)
    
    map_service = MapService()
    
    # Add a marker
    map_service.add_marker(
        latitude=25.3244,
        longitude=82.9789,
        popup="Varanasi",
        color="red",
        icon="info-sign"
    )
    
    map_service.save_map("example_single_marker.html")
    print("Map saved!")
    
    # Example 2: Source and Destination Map
    print("\n" + "=" * 50)
    print("Example 2: Source and Destination Map")
    print("=" * 50)
    
    # Get coordinates for source and destination
    source_addr = "Connaught Place, Delhi, India"
    dest_addr = "India Gate, Delhi, India"
    
    source_coords = geocoder.get_coordinates(source_addr)
    dest_coords = geocoder.get_coordinates(dest_addr)
    
    if source_coords and dest_coords:
        map_service2 = MapService(center=source_coords, zoom_start=12)
        
        map_service2.add_source_destination(
            source_coords=source_coords,
            destination_coords=dest_coords,
            source_label=source_addr,
            destination_label=dest_addr
        )
        
        map_service2.save_map("example_source_destination.html")
        print("Map with source and destination saved!")
    
    # Example 3: Multiple markers
    print("\n" + "=" * 50)
    print("Example 3: Map with Multiple Markers")
    print("=" * 50)
    
    locations = [
        {
            "latitude": 25.3244,
            "longitude": 82.9789,
            "popup": "Varanasi",
            "color": "red",
            "icon": "info-sign"
        },
        {
            "latitude": 27.1767,
            "longitude": 78.0081,
            "popup": "Taj Mahal, Agra",
            "color": "blue",
            "icon": "monument"
        },
        {
            "latitude": 19.0760,
            "longitude": 72.8777,
            "popup": "Gateway of India, Mumbai",
            "color": "green",
            "icon": "landmark"
        }
    ]
    
    map_service3 = MapService(center=(locations[0]["latitude"], locations[0]["longitude"]), zoom_start=6)
    map_service3.add_multiple_markers(locations)
    map_service3.save_map("example_multiple_markers.html")
    print("Map with multiple markers saved!")


if __name__ == "__main__":
    main()
