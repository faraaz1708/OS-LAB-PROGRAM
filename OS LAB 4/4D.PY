processes = [
    ["P1", 0, 5, 2],
    ["P2", 1, 3, 3],
    ["P3", 2, 8, 1],
    ["P4", 3, 6, 4]
]

time = 0
done = []
total_wt = 0
total_tat = 0

print("Priority Scheduling")

while len(done) < 4:
    ready = [p for p in processes
             if p[0] not in done and p[1] <= time]

    if not ready:
        time += 1
        continue

    p = min(ready, key=lambda x: x[3])
    name, at, bt, pr = p

    wt = time - at
    time += bt
    tat = time - at

    total_wt += wt
    total_tat += tat

    print(name, "WT:", wt, "TAT:", tat)
    done.append(name)

print("Average WT:", total_wt / 4)
print("Average TAT:", total_tat / 4)