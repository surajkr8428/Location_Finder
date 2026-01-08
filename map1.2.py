import folium
# import geocoder
from IPython.display import display
# importing geopy library
from geopy.geocoders import Nominatim

# def Source_Address():
city1 = input("Enter Source City: ")
source_city = "Get " + city1
source_place = input("Enter Source Area: ") + " " + city1
source_loc = Nominatim(user_agent = source_city)
source_getLoc = source_loc.geocode(source_place)
source_adrs = source_place.split()

# printing address
print(source_getLoc.address)

# printing latitude and longitude
print("Latitude = ", source_getLoc.latitude, "\n")
print("Longitude = ", source_getLoc.longitude)

mymap = folium.Map(location = [source_getLoc.latitude,source_getLoc.longitude], zoom_start = 15)

source_marker = folium.Marker(
[source_getLoc.latitude,source_getLoc.longitude],
popup = source_adrs[0],
icon = folium.Icon(color = "green",icon = "home"),
tooltip=source_adrs[0]
)
source_marker.add_to(mymap)

# def Destination_Address(): 
city2 = input("Enter Destination City: ")
destination_city = "Get " + city2
destination_place = input("Enter Destination Area: ") + " " + city2

# destination_place = destination_place + destination_city
destination_loc = Nominatim(user_agent = destination_city)
destination_getLoc = destination_loc.geocode(destination_place)
destination_adrs = destination_place.split()

# printing address
print(destination_getLoc.address)

# printing latitude and longitude
print("Latitude = ", destination_getLoc.latitude, "\n")
print("Longitude = ", destination_getLoc.longitude)

# destination_mymap = folium.Map(location = [destination_getLoc.latitude,destination_getLoc.longitude], zoom_start = 20)

destination_marker = folium.Marker(
[destination_getLoc.latitude,destination_getLoc.longitude],
popup = destination_adrs[0],
icon = folium.Icon(color = "red",icon = "home"),
tooltip=destination_adrs[0]
)
destination_marker.add_to(mymap)
display(mymap)
  
