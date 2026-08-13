from math import radians, sin, cos, sqrt, atan2


def haversine_distance(coord1, coord2):
    """
    Calculate distance between two coordinates in kilometers.

    coord1 = (latitude, longitude)
    coord2 = (latitude, longitude)
    """

    lat1, lon1 = coord1
    lat2, lon2 = coord2

    earth_radius = 6371.0

    lat1 = radians(lat1)
    lon1 = radians(lon1)
    lat2 = radians(lat2)
    lon2 = radians(lon2)

    dlat = lat2 - lat1
    dlon = lon2 - lon1

    a = (
        sin(dlat / 2) ** 2
        + cos(lat1) * cos(lat2) * sin(dlon / 2) ** 2
    )

    c = 2 * atan2(sqrt(a), sqrt(1 - a))

    return earth_radius * c


def create_distance_matrix(coordinates):
    """
    Create a distance matrix for all locations.

    coordinates:
        Dictionary containing location names and (latitude, longitude).

    Returns:
        Location names and distance matrix in kilometers.
    """

    locations = list(coordinates.keys())
    n = len(locations)

    matrix = [[0.0 for _ in range(n)] for _ in range(n)]

    for i in range(n):
        for j in range(n):

            if i != j:
                matrix[i][j] = haversine_distance(
                    coordinates[locations[i]],
                    coordinates[locations[j]]
                )

    return locations, matrix


def calculate_route_distance(route, distance_matrix):
    """
    Calculate total distance of a route.

    route:
        List of location indexes.

    distance_matrix:
        Distance matrix in kilometers.
    """

    total_distance = 0.0

    for i in range(len(route) - 1):
        current = route[i]
        next_location = route[i + 1]

        total_distance += distance_matrix[current][next_location]

    return total_distance