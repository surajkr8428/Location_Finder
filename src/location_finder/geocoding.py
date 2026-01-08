"""
Geocoding module for converting addresses to coordinates and vice versa.
"""

from geopy.geocoders import Nominatim
from typing import Dict, Optional, Tuple


class GeocodeService:
    """Service for geocoding addresses using Nominatim."""
    
    def __init__(self, user_agent: str = "location_finder"):
        """
        Initialize the GeocodeService.
        
        Args:
            user_agent: User agent string for Nominatim API requests
        """
        self.geolocator = Nominatim(user_agent=user_agent)
    
    def geocode_address(self, address: str) -> Optional[Dict]:
        """
        Convert an address string to coordinates.
        
        Args:
            address: The address to geocode
            
        Returns:
            Dictionary with address, latitude, longitude, or None if not found
        """
        try:
            location = self.geolocator.geocode(address)
            if location:
                return {
                    "address": location.address,
                    "latitude": location.latitude,
                    "longitude": location.longitude,
                    "coordinates": (location.latitude, location.longitude)
                }
            return None
        except Exception as e:
            raise Exception(f"Geocoding error for '{address}': {str(e)}")
    
    def get_coordinates(self, address: str) -> Optional[Tuple[float, float]]:
        """
        Get latitude and longitude for an address.
        
        Args:
            address: The address to geocode
            
        Returns:
            Tuple of (latitude, longitude) or None if not found
        """
        result = self.geocode_address(address)
        return result["coordinates"] if result else None
    
    def reverse_geocode(self, latitude: float, longitude: float) -> Optional[str]:
        """
        Convert coordinates to an address (reverse geocoding).
        
        Args:
            latitude: Latitude coordinate
            longitude: Longitude coordinate
            
        Returns:
            Address string or None if not found
        """
        try:
            location = self.geolocator.reverse(f"{latitude}, {longitude}")
            return location.address if location else None
        except Exception as e:
            raise Exception(f"Reverse geocoding error: {str(e)}")
