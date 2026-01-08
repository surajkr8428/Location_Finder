"""
Unit tests for mapping module
"""

import unittest
import os
from src.location_finder.mapping import MapService


class TestMapService(unittest.TestCase):
    
    def setUp(self):
        self.map_service = MapService()
    
    def test_map_creation(self):
        """Test that a map is created"""
        self.assertIsNotNone(self.map_service.map)
    
    def test_add_marker(self):
        """Test adding a marker to the map"""
        self.map_service.add_marker(
            latitude=28.6139,
            longitude=77.2090,
            popup="Test Location"
        )
        # If no exception is raised, test passes
        self.assertTrue(True)
    
    def test_save_map(self):
        """Test saving map to file"""
        test_file = "test_map.html"
        self.map_service.save_map(test_file)
        self.assertTrue(os.path.exists(test_file))
        os.remove(test_file)


if __name__ == "__main__":
    unittest.main()
