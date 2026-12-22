"""
lap_times=[92.1,93.67,90.56,96.789]
for lap in lap_times:
    print(lap)
    """

#using range() function
"""
n=int(input("Enter number of laps: "))
for lap_no in range(1,n+1):
    print("lap ",lap_no)
"""

#using enumurate() function
"""
lap_times=[92.1,93.67,90.56,96.789]
for lap_no,lap_time in enumerate(lap_times,start=1):
    print("lap ",lap_no," time ",lap_time)
print("Minimum lap time: ",min(lap_times))
"""
"""
count=3
while count>0:
    print(count)
    count-=1
print("Blast off!")

"""
"""
lap_times=[90.1,67.67,87.56,93.789]
for lap in lap_times:
    if lap>93:
        continue
    print("lap ",lap)
"""
"""
lap_times=[90.1,67.67,87.56,93.789]
quick_laps=[lap for lap in lap_times if lap <= 90]
print("Quick laps: ",quick_laps)
slow_laps=[lap for lap in lap_times if lap > 90]
print("Slow laps: ",slow_laps)
"""
"""
lap_times=[90.8,91.2,90.5]
for lap in lap_times:
    print("lap ",lap)
"""
"""
for i in range(1,11):
    if(i%2==0):
        print(i)
"""
"""
count=5
while count>0:
    print(count)
    count-=1
print("GO!!!!!")
"""

"""
laps=[91.4,92.3,90.9,93.0]
quick_laps=[lap for lap in laps if lap<=92]
print("Quick laps: ",quick_laps)
"""
"""
system="DRS"
print(system[1])
"""
"""
name = "  f1  "
n="george russell"  
print(name)       
print(name.strip())   
print(name.upper())
print(n.title())
print(n.replace("george","carmen"))
print(n.split())
print(n.strip().title())
"""
"""
driver="Lewis Hamilton"
lap_time=91.24567
print(f"{driver} completed the lap in {lap_time:.3f} seconds.")
"""
"""
best_laps={"Lewis Hamilton": 91.24567, "Max Verstappen": 90.98765,
           "george russell": 93.12345, "Charles Leclerc": 92.34567}
print(best_laps["george russell"])
print(best_laps.get("Max Verstappen"))
for driver, lap_time in best_laps.items():
    print(f"{driver} completed the lap in {lap_time:.3f} seconds.")
print("Best lap time: ",min(best_laps.values()))
print("Worst lap time: ",max(best_laps.values()))
print("Average lap time: ",sum(best_laps.values())/len(best_laps))
print("Number of drivers: ",len(best_laps))
print("Drivers: ",list(best_laps.keys()))
print("Lap times: ",list(best_laps.values()))
print("Sorted lap times: ",sorted(best_laps.values()))
print("Sorted drivers by lap time: ",sorted(best_laps.items(), key=lambda x: x[1]))
print("Sorted drivers by name: ",sorted(best_laps.items(), key=lambda x: x[0]))
"""
"""
name="mAx verstappen"
print(name)
print(name.lower().title())
"""
"""
s='DRS'
print(s)
print(s[2])
"""

import math
print(math.pi)
print(math.sqrt(math.pi))
