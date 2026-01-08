"""
Routing module for finding routes and paths between locations.
"""

from typing import List, Tuple, Optional
import osmnx as ox
import networkx as nx
import folium


class RoutingService:
    """Service for route finding and path analysis."""
    
    def __init__(self):
        """Initialize the RoutingService."""
        self.G = None  # Graph
        self.source_coords = None
        self.destination_coords = None
    
    def setup_route(self,
                    source: str,
                    destination: str,
                    network_type: str = "drive",
                    distance: float = 100000) -> None:
        """
        Setup a route between source and destination.
        
        Args:
            source: Source address/location
            destination: Destination address/location
            network_type: Type of network (drive, walk, bike, all)
            distance: Buffer distance in meters for network search
        """
        try:
            self.source_coords = ox.geocode(source)
            self.destination_coords = ox.geocode(destination)
            
            # Download road network
            self.G = ox.graph_from_point(
                self.source_coords,
                dist=distance,
                network_type=network_type
            )
            print(f"✓ Road network loaded with {len(self.G.nodes())} nodes and {len(self.G.edges())} edges")
        except Exception as e:
            raise Exception(f"Route setup error: {str(e)}")
    
    def find_single_path(self) -> Optional[List[int]]:
        """
        Find a single shortest path between source and destination.
        
        Returns:
            List of node IDs representing the path, or None if no path found
        """
        if self.G is None:
            raise Exception("Route not setup. Call setup_route() first.")
        
        try:
            orig_node = ox.distance.nearest_nodes(
                self.G, 
                self.source_coords[1], 
                self.source_coords[0]
            )
            dest_node = ox.distance.nearest_nodes(
                self.G,
                self.destination_coords[1],
                self.destination_coords[0]
            )
            
            path = nx.shortest_path(self.G, orig_node, dest_node, weight="length")
            return path
        except nx.NetworkXNoPath:
            return None
        except Exception as e:
            raise Exception(f"Path finding error: {str(e)}")
    
    def find_multiple_paths(self, max_paths: int = 3, cutoff: int = 15) -> List[List[int]]:
        """
        Find multiple alternative paths between source and destination.
        
        Args:
            max_paths: Maximum number of paths to find
            cutoff: Maximum path length to consider
            
        Returns:
            List of paths, each path is a list of node IDs
        """
        if self.G is None:
            raise Exception("Route not setup. Call setup_route() first.")
        
        try:
            orig_node = ox.distance.nearest_nodes(
                self.G,
                self.source_coords[1],
                self.source_coords[0]
            )
            dest_node = ox.distance.nearest_nodes(
                self.G,
                self.destination_coords[1],
                self.destination_coords[0]
            )
            
            all_paths = list(
                nx.all_simple_paths(
                    self.G,
                    source=orig_node,
                    target=dest_node,
                    cutoff=cutoff
                )
            )[:max_paths]
            
            print(f"Found {len(all_paths)} path(s)")
            return all_paths
        except nx.NetworkXNoPath:
            return []
        except Exception as e:
            raise Exception(f"Multiple path finding error: {str(e)}")
    
    def visualize_paths(self, paths: List[List[int]], output_file: str = None) -> None:
        """
        Visualize paths on interactive maps.
        
        Args:
            paths: List of paths to visualize
            output_file: Optional output filename template
        """
        if self.G is None:
            raise Exception("Route not setup. Call setup_route() first.")
        
        for i, path in enumerate(paths):
            try:
                route_map = ox.plot_route_folium(self.G, path, route_color="blue")
                
                # Add source and destination markers
                folium.Marker(
                    location=[self.source_coords[0], self.source_coords[1]],
                    popup="Source",
                    icon=folium.Icon(color="green")
                ).add_to(route_map)
                
                folium.Marker(
                    location=[self.destination_coords[0], self.destination_coords[1]],
                    popup="Destination",
                    icon=folium.Icon(color="red")
                ).add_to(route_map)
                
                filename = output_file or f"path_{i+1}.html"
                route_map.save(filename)
                print(f"✓ Path {i+1} saved to {filename}")
            except Exception as e:
                print(f"✗ Error visualizing path {i+1}: {str(e)}")
    
    def get_path_distance(self, path: List[int]) -> float:
        """
        Calculate total distance of a path.
        
        Args:
            path: List of node IDs
            
        Returns:
            Total distance in meters
        """
        if self.G is None:
            raise Exception("Route not setup. Call setup_route() first.")
        
        distance = 0
        for i in range(len(path) - 1):
            u, v = path[i], path[i + 1]
            distance += self.G[u][v][0]["length"]
        
        return distance
