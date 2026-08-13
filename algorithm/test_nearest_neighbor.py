from nearest_neighbor import nearest_neighbor
from distance import create_distance_matrix, calculate_route_distance


# Real city coordinates
coordinates = {
    "Pune": (18.5213738, 73.8545071),
    "Mumbai": (19.054999, 72.8692035),
    "Nashik": (20.0112475, 73.7902364),
    "Kolhapur": (16.7028412, 74.2405329)
}


# Create distance matrix
locations, distance_matrix = create_distance_matrix(coordinates)


# Start from Pune (index 0)
route = nearest_neighbor(distance_matrix, start=0)


# Display locations
print("Locations:", locations)


# Display optimized route
print("Optimized Route:")

for index in route:
    print(locations[index])


# Calculate total distance
total_distance = calculate_route_distance(
    route,
    distance_matrix
)


# Display total distance
print(f"\nTotal Distance: {total_distance:.2f} km")