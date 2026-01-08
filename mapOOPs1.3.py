# import folium
# # import geocoder
# from IPython.display import display

# # importing geopy library
# from geopy.geocoders import Nominatim

# class Source: 
#     # def __init__(self):
#     #     pass  
     
#     def Source_detail(self):
#         source_city = "Get" + input("Enter Source City: ")
#         source_area = input("Enter Area: ") + source_city
#         source_loc = Nominatim(user_agent = source_city)
#         source_getLoc = source_loc.geocode(source_area)
#         source_adrs = source_area.split()
        
        
#         # return source_city, source_area,source_getLoc,source_adrs

    
# class Destination:
    
#     # def __init__(self):
#     #     pass
    
#     def Destination_detail(self):
#         destination_city = "Get" + input("Enter Destination City: ")
#         destination_area = input("Enter Area: ") + destination_city
#         destination_loc = Nominatim(user_agent = destination_city)
#         destination_getLoc = destination_loc.geocode(destination_area)
#         destination_adrs = destination_area.split()
        
#         # return destination_city,destination_area,destination_getLoc,destination_adrs
    
    
# class Display_Map(Source,Destination):
    
#     def __init__(self):
        
#         self.src_getLoc = src.source_getLoc
#         self.src_addr = src.source_addr
        
#         self.dst_getLoc = dst.destination_getLoc
#         self.dst_addr = dst.destination_addr
    
#     def Map_Details(self):
#         src.Source_detail()
        
#         # printing Source address
#         #print(src.source_getLoc.address)
#         print(self.src_addr)

#         # printing latitude and longitude
#         # print("Latitude = ", src.source_getLoc.latitude, "\n")
#         # print("Longitude = ", src.source_getLoc.longitude)
#         print("Latitude = ", self.src_getLoc.latitude, "\n")
#         print("Longitude = ", self.src_getLoc.longitude)
        
#         dst.Destination_detail()
        
        
#         # printing Destination address
#         #print(dst.destination_getLoc.address)
#         print(self.dst_addr)

#         # printing latitude and longitude
#         # print("Latitude = ", dst.destination_getLoc.latitude, "\n")
#         # print("Longitude = ", dst.destination_getLoc.longitude)
#         print("Latitude = ", self.dst_getLoc.latitude, "\n")
#         print("Longitude = ", self.dst_getLoc.longitude)
        
#     def Map(self):
        
#         mymap = folium.Map(location = [self.src_getLoc.latitude,self.src_getLoc.longitude], zoom_start = 10)
        
#         ##  Source
#         source_marker = folium.Marker(
#         [self.src_getLoc.latitude,self.src_getLoc.longitude],
#         popup = self.src_addr[0],
#         icon = folium.Icon(color = "green",icon = "home"),
#         tooltip = self.src_addr[0]
#         )
#         source_marker.add_to(mymap)
        
#         ##  Destination
#         destination_marker = folium.Marker(
#         [self.dst_getLoc.latitude,self.dst_getLoc.longitude],
#         popup = self.dst_addr[0],
#         icon = folium.Icon(color = "red",icon = "home"),
#         tooltip = self.dst_addr[0]
#         )
#         destination_marker.add_to(mymap)
#         display(mymap)
    
# src = Source()
# dst = Destination()
# dsp = Display_Map()
# dsp.Map_Details()
# dsp.Map()
        
        
import folium
from IPython.display import display
from geopy.geocoders import Nominatim

class Source:
    def Source_detail(self):
        self.city1 = input("Enter Source City: ")
        self.source_city = "Get " + self.city1
        self.source_area = input("Enter Source Area: ") + " " + self.city1
        geolocator = Nominatim(user_agent=self.source_city)
        self.source_getLoc = geolocator.geocode(self.source_area)

        if self.source_getLoc is None:
            print(f"❌ Could not find location for '{self.source_area}'. Please try again.")
            exit()
        self.source_adrs = self.source_area.split()

class Destination:
    def Destination_detail(self):
        self.city2 = input("Enter Destination City: ")
        self.destination_city = "Get " + self.city2
        self.destination_area = input("Enter Destination Area: ") + " " + self.city2
        geolocator = Nominatim(user_agent=self.destination_city)
        self.destination_getLoc = geolocator.geocode(self.destination_area)

        if self.destination_getLoc is None:
            print(f"❌ Could not find location for '{self.destination_area}'. Please try again.")
            exit()
        self.destination_adrs = self.destination_area.split()



class Display_Map:
    def __init__(self):
        self.src = Source()
        self.dst = Destination()
        
    def Map_Details(self):
        self.src.Source_detail()
        print("\n🔹 Source Address:")
        print(self.src.source_getLoc.address)
        print("Latitude:", self.src.source_getLoc.latitude)
        print("Longitude:", self.src.source_getLoc.longitude)

        self.dst.Destination_detail()
        print("\n🔹 Destination Address:")
        print(self.dst.destination_getLoc.address)
        print("Latitude:", self.dst.destination_getLoc.latitude)
        print("Longitude:", self.dst.destination_getLoc.longitude)

    def Map(self):
        mymap = folium.Map(location=[self.src.source_getLoc.latitude, self.src.source_getLoc.longitude], zoom_start=6)

        # Source Marker
        folium.Marker(
            [self.src.source_getLoc.latitude, self.src.source_getLoc.longitude],
            popup=self.src.source_adrs[0],
            tooltip=self.src.source_adrs[0],
            icon=folium.Icon(color="green", icon="home")
        ).add_to(mymap)

        # Destination Marker
        folium.Marker(
            [self.dst.destination_getLoc.latitude, self.dst.destination_getLoc.longitude],
            popup=self.dst.destination_adrs[0],
            tooltip=self.dst.destination_adrs[0],
            icon=folium.Icon(color="red", icon="home")
        ).add_to(mymap)

        # Optionally fit the map to both locations
        mymap.fit_bounds([
            [self.src.source_getLoc.latitude, self.src.source_getLoc.longitude],
            [self.dst.destination_getLoc.latitude, self.dst.destination_getLoc.longitude]
        ])

        display(mymap)


# Run the program
if __name__ == "__main__":
    dsp = Display_Map()
    dsp.Map_Details()
    dsp.Map()
