def calculate_route_distance(route, distance_matrix):
    """
    Calculate the total distance of a route.
    """

    total_distance = 0.0

    for i in range(len(route) - 1):
        total_distance += distance_matrix[route[i]][route[i + 1]]

    return total_distance


def two_opt(route, distance_matrix):
    """
    Improve a route using the 2-opt optimization algorithm.
    """

    best_route = route[:]
    best_distance = calculate_route_distance(
        best_route,
        distance_matrix
    )

    improved = True

    while improved:

        improved = False

        for i in range(1, len(best_route) - 2):

            for j in range(i + 1, len(best_route)):

                new_route = best_route[:]

                new_route[i:j] = reversed(new_route[i:j])

                new_distance = calculate_route_distance(
                    new_route,
                    distance_matrix
                )

                if new_distance < best_distance:

                    best_route = new_route
                    best_distance = new_distance
                    improved = True

        if not improved:
            break

    return best_route