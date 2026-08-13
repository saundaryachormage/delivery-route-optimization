from nearest_neighbor import nearest_neighbor
from distance import create_distance_matrix, calculate_route_distance
from two_opt import two_opt
from eta import calculate_eta


def optimize_route(coordinates, start=0, average_speed=40):
    """
    Generate an optimized delivery route.

    Steps:
    1. Create distance matrix
    2. Generate initial route using Nearest Neighbor
    3. Improve route using 2-opt
    4. Calculate total distance
    5. Calculate estimated travel time
    """

    # Create distance matrix
    locations, distance_matrix = create_distance_matrix(coordinates)

    # Generate initial route
    initial_route = nearest_neighbor(
        distance_matrix,
        start=start
    )

    # Optimize route using 2-opt
    optimized_route = two_opt(
        initial_route,
        distance_matrix
    )

    # Calculate total distance
    total_distance = calculate_route_distance(
        optimized_route,
        distance_matrix
    )

    # Calculate ETA
    hours, minutes = calculate_eta(
        total_distance,
        average_speed
    )

    # Convert indexes to location names
    optimized_locations = [
        locations[index]
        for index in optimized_route
    ]

    return {
        "route": optimized_locations,
        "total_distance_km": round(total_distance, 2),
        "estimated_time_hours": hours,
        "estimated_time_minutes": minutes
    }