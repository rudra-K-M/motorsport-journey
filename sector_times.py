laps = [
    [30.1, 32.4, 29.6],
    [29.8, 32.9, 29.9],
    [30.3, 32.1, 29.4],
]

for lap_no, sectors in enumerate(laps, start=1):
    print(f"Lap {lap_no}: {sum(sectors):.3f}")

best1 = min(lap[0] for lap in laps)
best2 = min(lap[1] for lap in laps)
best3 = min(lap[2] for lap in laps)

print(f"Best sector 1: {best1:.3f}")
print(f"Best sector 2: {best2:.3f}")
print(f"Best sector 3: {best3:.3f}")
print(f"Ideal lap: {best1 + best2 + best3:.3f}")