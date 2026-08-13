from eta import calculate_eta


total_distance = 608.51

hours, minutes = calculate_eta(total_distance)


print(f"Total Distance: {total_distance:.2f} km")
print(f"Estimated Travel Time: {hours} hours {minutes} minutes")