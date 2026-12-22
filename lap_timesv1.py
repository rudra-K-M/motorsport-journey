import statistics as stats

lap_times = [92.104, 93.671, 90.562, 96.789, 91.238,
             90.987, 92.450, 89.876, 94.120, 91.665,
             90.314, 93.002, 95.431, 89.542, 91.090,
             92.783, 90.205, 94.867, 91.512, 89.998]

print("-----------LAP TIME ANALYSIS-----------")
print("                                       ")
fastest_lap_time = min(lap_times)
print("Fastest lap time: ", fastest_lap_time)

average=stats.mean(lap_times)
print("the average lap time is: ",stats.mean(lap_times))
print("\n")
for lap_no, lap_time in enumerate(lap_times, start=1):
    gap = lap_time - min(lap_times)
    print("Lap ", lap_no, " time ", lap_time, f"({gap:+.3f})")
print("---------------------------------------")    