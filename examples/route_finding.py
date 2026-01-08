"""
Example: Finding and visualizing routes between locations
"""

from src.location_finder.routing import RoutingService


def main():
    print("=" * 60)
    print("Route Finding Example")
    print("=" * 60)
    
    # Initialize routing service
    router = RoutingService()
    
    # Define source and destination
    source = "Connaught Place, Delhi, India"
    destination = "New Delhi Railway Station, Delhi, India"
    
    print(f"\nFinding routes from:\n  {source}\nto:\n  {destination}\n")
    
    # Setup the route
    try:
        router.setup_route(
            source=source,
            destination=destination,
            network_type="drive",
            distance=50000  # 50km buffer
        )
    except Exception as e:
        print(f"Error setting up route: {e}")
        return
    
    # Example 1: Find single shortest path
    print("=" * 60)
    print("Finding Single Shortest Path...")
    print("=" * 60)
    
    path = router.find_single_path()
    if path:
        distance = router.get_path_distance(path)
        print(f"✓ Path found with {len(path)} nodes")
        print(f"  Distance: {distance / 1000:.2f} km")
        
        # Visualize the path
        router.visualize_paths([path], "example_route_shortest.html")
    else:
        print("✗ No path found")
    
    # Example 2: Find multiple alternative paths
    print("\n" + "=" * 60)
    print("Finding Multiple Alternative Paths...")
    print("=" * 60)
    
    paths = router.find_multiple_paths(max_paths=3, cutoff=20)
    
    if paths:
        for i, p in enumerate(paths, 1):
            distance = router.get_path_distance(p)
            print(f"Path {i}: {len(p)} nodes, Distance: {distance / 1000:.2f} km")
        
        # Visualize all paths
        router.visualize_paths(paths, "example_route_alternative.html")
    else:
        print("✗ No alternative paths found")


if __name__ == "__main__":
    main()
