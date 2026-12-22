import statistics as stats
lap_times = []
with open("laps.txt") as file:
    for line in file:
        lap_times.append(float(line))

fastest_lap_time = min(lap_times)
print("Fastest lap time: ", fastest_lap_time)

average = stats.mean(lap_times)
print("the average lap time is: ", average)

print(f"Consistency: {stats.stdev(lap_times):.3f}")

for lap_no, lap_time in enumerate(lap_times, start=1):
    print("Lap ", lap_no, " time ", lap_time)
    gap = lap_time - fastest_lap_time
    print(f"the gap is: {gap:.3f} ")