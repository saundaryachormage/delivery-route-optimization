from optimizer import optimize_route


# Real city coordinates
coordinates = {
    "Pune": (18.5213738, 73.8545071),
    "Mumbai": (19.054999, 72.8692035),
    "Nashik": (20.0112475, 73.7902364),
    "Kolhapur": (16.7028412, 74.2405329)
}


# Optimize delivery route
result = optimize_route(
    coordinates,
    start=0,
    average_speed=40
)


# Display result
print("Optimized Route:")

for location in result["route"]:
    print(location)


print(f"\nTotal Distance: {result['total_distance_km']:.2f} km")

print(
    f"Estimated Travel Time: "
    f"{result['estimated_time_hours']} hours "
    f"{result['estimated_time_minutes']} minutes"
)