def calculate_eta(total_distance, average_speed=40):
    """
    Calculate estimated travel time.

    total_distance: distance in kilometers
    average_speed: speed in km/h

    Returns:
        Estimated time in hours and minutes.
    """

    if average_speed <= 0:
        raise ValueError("Average speed must be greater than 0.")

    time_hours = total_distance / average_speed

    hours = int(time_hours)
    minutes = round((time_hours - hours) * 60)

    if minutes == 60:
        hours += 1
        minutes = 0

    return hours, minutes
