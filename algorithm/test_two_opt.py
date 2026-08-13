from nearest_neighbor import nearest_neighbor
from distance import create_distance_matrix, calculate_route_distance
from two_opt import two_opt


# Real city coordinates
coordinates = {
    "Pune": (18.5213738, 73.8545071),
    "Mumbai": (19.054999, 72.8692035),
    "Nashik": (20.0112475, 73.7902364),
    "Kolhapur": (16.7028412, 74.2405329)
}


# Create distance matrix
locations, distance_matrix = create_distance_matrix(coordinates)


# Step 1: Create initial route using Nearest Neighbor
initial_route = nearest_neighbor(
    distance_matrix,
    start=0
)


# Distance before 2-opt
initial_distance = calculate_route_distance(
    initial_route,
    distance_matrix
)


# Step 2: Improve route using 2-opt
optimized_route = two_opt(
    initial_route,
    distance_matrix
)


# Distance after 2-opt
optimized_distance = calculate_route_distance(
    optimized_route,
    distance_matrix
)


# Display results
print("Initial Route:")

for index in initial_route:
    print(locations[index])


print(f"\nInitial Distance: {initial_distance:.2f} km")


print("\nOptimized Route:")

for index in optimized_route:
    print(locations[index])


print(f"\nOptimized Distance: {optimized_distance:.2f} km")