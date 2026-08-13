from distance import create_distance_matrix


coordinates = {
    "Pune": (18.5213738, 73.8545071),
    "Mumbai": (19.054999, 72.8692035),
    "Nashik": (20.0112475, 73.7902364),
    "Kolhapur": (16.7028412, 74.2405329)
}


locations, matrix = create_distance_matrix(coordinates)


print("Locations:")
print(locations)

print("\nDistance Matrix (km):")

for row in matrix:
    print([round(distance, 2) for distance in row])