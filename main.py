import phonenumbers
import folium
from myphone import number
import opencage

from phonenumbers import geocoder

pepnumber = phonenumbers.parse(number)

location = geocoder.description_for_number(pepnumber, "en")
print(location)

from phonenumbers import carrier

service_provider = phonenumbers.parse(number)
print(carrier.name_for_number(service_provider, "en"))


from opencage.geocoder import opencageGeocode #open a account in opencagedata get API key ...

key =''

geocoder = opencageGeocode(key)
query =str(location)
results = geocoder.geocode(query)

latitute =results [0] ['geometry'] ['latitute']
lang= results [0]['geometry']['lang']

print(latitute ,lang)



myMap = folium.Map(location =[latitute ,lang]), zoom_start=_9)
folium.Marker([latitute ,lang], popup=location).add_to(myMap)
myMap.save("mylocation.html")
