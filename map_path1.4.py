import osmnx as ox
import networkx as nx

# Step 1: Define places
source = "Connaught Place, Delhi, India"
destination = "Andheri, Mumbai, India"

# Step 2: Get coordinates
source_point = ox.geocode(source)
destination_point = ox.geocode(destination)

# Step 3: Download road network between source and destination (driving mode)
# (buffer=100000 gives a large enough area; adjust as needed)
G = ox.graph_from_point(source_point, dist=100000, network_type='drive')

# Step 4: Find nearest nodes on the graph
orig_node = ox.distance.nearest_nodes(G, source_point[1], source_point[0])
dest_node = ox.distance.nearest_nodes(G, destination_point[1], destination_point[0])

# Step 5: Find all simple paths (use with caution — this is combinatorially large)
# LIMIT paths to, say, 3 for demo
all_paths = list(nx.all_simple_paths(G, source=orig_node, target=dest_node, cutoff=15))
print(f"Found {len(all_paths)} paths.")

# Step 6: Visualize the first 3 paths (optional)
for i, path in enumerate(all_paths[:3]):
    route_map = ox.plot_route_folium(G, path, route_color="blue")
    route_map.save(f"path_{i+1}.html")
