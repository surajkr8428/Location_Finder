import folium
# import geocoder
from IPython.display import display

# importing geopy library
from geopy.geocoders import Nominatim

cty = input("Enter name of city: ")
cty = "Get " + cty

# calling the Nominatim tool
loc = Nominatim(user_agent = cty)
# loc = Nominatim(user_agent="Get Varanasi")

# entering the location name
place = input("Enter Place: ")
getLoc = loc.geocode(place)
# getLoc = loc.geocode("Railway Station Varanasi")

# printing address
print(getLoc.address)

# printing latitude and longitude
print("Latitude = ", getLoc.latitude, "\n")
print("Longitude = ", getLoc.longitude)

mymap = folium.Map(location = [getLoc.latitude,getLoc.longitude], zoom_start = 16)

folium.Marker(
    [getLoc.latitude,getLoc.longitude],
    popup = "Varanasi",
    icon = folium.Icon(color = "red",icon = "info-sign")
).add_to(mymap)

display(mymap)