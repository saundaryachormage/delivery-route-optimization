from distance import haversine_distance


pune = (18.5204, 73.8567)
mumbai = (19.0760, 72.8777)

distance = haversine_distance(pune, mumbai)

print(f"Pune to Mumbai distance: {distance:.2f} km")