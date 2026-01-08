"""
Mapping module for creating and visualizing maps with Folium.
"""

import folium
from typing import Dict, List, Tuple, Optional


class MapService:
    """Service for creating and managing interactive maps."""
    
    def __init__(self, center: Tuple[float, float] = None, zoom_start: int = 13):
        """
        Initialize the MapService.
        
        Args:
            center: Tuple of (latitude, longitude) for map center
            zoom_start: Initial zoom level for the map
        """
        self.center = center or (20.0, 77.0)  # Default to India
        self.zoom_start = zoom_start
        self.map = self._create_map()
    
    def _create_map(self) -> folium.Map:
        """Create a new Folium map."""
        return folium.Map(
            location=self.center,
            zoom_start=self.zoom_start
        )
    
    def reset_map(self):
        """Reset the map to its initial state."""
        self.map = self._create_map()
    
    def add_marker(self, 
                   latitude: float, 
                   longitude: float, 
                   popup: str = "Marker",
                   tooltip: str = None,
                   color: str = "blue",
                   icon: str = "info-sign") -> None:
        """
        Add a marker to the map.
        
        Args:
            latitude: Marker latitude
            longitude: Marker longitude
            popup: Popup text when marker is clicked
            tooltip: Tooltip text on hover
            color: Marker color (blue, green, red, etc.)
            icon: Icon name from Font Awesome
        """
        folium.Marker(
            location=[latitude, longitude],
            popup=popup,
            tooltip=tooltip or popup,
            icon=folium.Icon(color=color, icon=icon)
        ).add_to(self.map)
    
    def add_multiple_markers(self, locations: List[Dict]) -> None:
        """
        Add multiple markers to the map.
        
        Args:
            locations: List of dicts with keys: latitude, longitude, popup, color, icon
        """
        for loc in locations:
            self.add_marker(
                latitude=loc["latitude"],
                longitude=loc["longitude"],
                popup=loc.get("popup", "Marker"),
                tooltip=loc.get("tooltip"),
                color=loc.get("color", "blue"),
                icon=loc.get("icon", "info-sign")
            )
    
    def add_source_destination(self, 
                               source_coords: Tuple[float, float],
                               destination_coords: Tuple[float, float],
                               source_label: str = "Source",
                               destination_label: str = "Destination") -> None:
        """
        Add source and destination markers to the map.
        
        Args:
            source_coords: Tuple of (latitude, longitude) for source
            destination_coords: Tuple of (latitude, longitude) for destination
            source_label: Label for source marker
            destination_label: Label for destination marker
        """
        self.add_marker(
            latitude=source_coords[0],
            longitude=source_coords[1],
            popup=source_label,
            color="green",
            icon="home"
        )
        
        self.add_marker(
            latitude=destination_coords[0],
            longitude=destination_coords[1],
            popup=destination_label,
            color="red",
            icon="home"
        )
        
        # Fit map to both locations
        self.map.fit_bounds([
            [source_coords[0], source_coords[1]],
            [destination_coords[0], destination_coords[1]]
        ])
    
    def save_map(self, filename: str = "map.html") -> None:
        """
        Save the map to an HTML file.
        
        Args:
            filename: Output filename
        """
        self.map.save(filename)
        print(f"Map saved to {filename}")
    
    def get_map(self) -> folium.Map:
        """Return the Folium map object."""
        return self.map
