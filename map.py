import folium

import geocoder


# importing geopy library
from geopy.geocoders import Nominatim

# calling the Nominatim tool
loc = Nominatim(user_agent="Get Varanasi")

# entering the location name
getLoc = loc.geocode("Railway Station Varanasi")

# printing address
print(getLoc.address)

# printing latitude and longitude
print("Latitude = ", getLoc.latitude, "\n")
print("Longitude = ", getLoc.longitude)




# g = geocoder.ip('me')
# print(g.latlng)

# def get_current_location():
#     try:
#         # Use 'me' to indicate your current IP address
#         g = geocoder.ip('me') 
#         if g.ok:
#             latitude = g.latlng[0]
#             longitude = g.latlng[1]
#             # city = g.city
#             # state = g.state
#             # country = g.country
#             return {
#                 "latitude": latitude,
#                 "longitude": longitude,
#                 # "city": city,
#                 # "state": state,
#                 # "country": country
#             }
#         else:
#             return "Could not retrieve location information."
#     except Exception as e:
#         return f"An error occurred: {e}"

# location_data = get_current_location()
# #print(location_data)

from IPython.display import display
# map_center = [25.304421,82.981020]

# g = geocoder.ip('me')
# map_center = []
# map_center.append(g.latlng[0])
# map_center.append(g.latlng[1])

mymap = folium.Map(location = [getLoc.latitude,getLoc.longitude], zoom_start = 16)

folium.Marker(
    # g.latlng,
    [getLoc.latitude,getLoc.longitude],
    popup = "Varanasi",
    icon = folium.Icon(color = "red",icon = "info-sign")
).add_to(mymap)

display(mymap)
#print(mymap)

