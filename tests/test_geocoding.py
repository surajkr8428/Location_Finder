"""
Unit tests for geocoding module
"""

import unittest
from src.location_finder.geocoding import GeocodeService


class TestGeocodeService(unittest.TestCase):
    
    def setUp(self):
        self.geocoder = GeocodeService()
    
    def test_geocode_address(self):
        """Test geocoding a valid address"""
        result = self.geocoder.geocode_address("Taj Mahal, Agra, India")
        self.assertIsNotNone(result)
        self.assertIn("latitude", result)
        self.assertIn("longitude", result)
        self.assertIn("address", result)
    
    def test_get_coordinates(self):
        """Test getting coordinates from address"""
        coords = self.geocoder.get_coordinates("Taj Mahal, Agra, India")
        self.assertIsNotNone(coords)
        self.assertEqual(len(coords), 2)
        self.assertIsInstance(coords[0], float)
        self.assertIsInstance(coords[1], float)
    
    def test_invalid_address(self):
        """Test geocoding an invalid address"""
        result = self.geocoder.geocode_address("INVALID_LOCATION_XYZ_123")
        self.assertIsNone(result)


if __name__ == "__main__":
    unittest.main()
