from geocoding import geocode_address


cities = [
    "Pune, Maharashtra, India",
    "Mumbai, Maharashtra, India",
    "Nashik, Maharashtra, India",
    "Kolhapur, Maharashtra, India"
]


for city in cities:

    coordinates = geocode_address(city)

    print(city)

    if coordinates:
        print("Latitude:", coordinates[0])
        print("Longitude:", coordinates[1])
    else:
        print("Location not found")

    print()