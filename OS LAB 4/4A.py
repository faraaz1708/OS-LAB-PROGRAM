processes = [
    ["P1", 0, 5],
    ["P2", 1, 3],
    ["P3", 2, 8],
    ["P4", 3, 6]
]

time = 0
total_wt = 0
total_tat = 0

print("FCFS Scheduling")

for name, at, bt in processes:
    time = max(time, at)
    wt = time - at
    time += bt
    tat = time - at

    total_wt += wt
    total_tat += tat

    print(name, "WT:", wt, "TAT:", tat)

print("Average WT:", total_wt / 4)
print("Average TAT:", total_tat / 4)