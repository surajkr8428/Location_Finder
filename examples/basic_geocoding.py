"""
Example: Basic geocoding and location lookup
"""

from src.location_finder.geocoding import GeocodeService


def main():
    # Initialize geocoding service
    geocoder = GeocodeService()
    
    # Example 1: Geocode a single address
    print("=" * 50)
    print("Example 1: Basic Geocoding")
    print("=" * 50)
    
    address = "Railway Station Varanasi, India"
    result = geocoder.geocode_address(address)
    
    if result:
        print(f"Address: {result['address']}")
        print(f"Latitude: {result['latitude']}")
        print(f"Longitude: {result['longitude']}")
    else:
        print(f"Could not find location for: {address}")
    
    # Example 2: Get coordinates
    print("\n" + "=" * 50)
    print("Example 2: Get Coordinates")
    print("=" * 50)
    
    address2 = "Taj Mahal, Agra, India"
    coords = geocoder.get_coordinates(address2)
    
    if coords:
        print(f"Address: {address2}")
        print(f"Coordinates: {coords}")
    
    # Example 3: Reverse geocoding
    print("\n" + "=" * 50)
    print("Example 3: Reverse Geocoding")
    print("=" * 50)
    
    if coords:
        reversed_address = geocoder.reverse_geocode(coords[0], coords[1])
        print(f"Coordinates: {coords}")
        print(f"Address: {reversed_address}")


if __name__ == "__main__":
    main()
