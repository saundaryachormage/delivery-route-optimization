def nearest_neighbor(distance_matrix, start=0):
    """
    Find a delivery route using the Nearest Neighbor algorithm.

    Parameters:
        distance_matrix: 2D list containing distances between locations
        start: index of starting location

    Returns:
        List containing the optimized delivery order
    """

    n = len(distance_matrix)

    visited = [False] * n
    route = [start]

    visited[start] = True

    current = start

    while len(route) < n:

        nearest = None
        shortest_distance = float("inf")

        for location in range(n):

            if not visited[location]:

                distance = distance_matrix[current][location]

                if distance < shortest_distance:
                    shortest_distance = distance
                    nearest = location

        route.append(nearest)
        visited[nearest] = True

        current = nearest

    return route