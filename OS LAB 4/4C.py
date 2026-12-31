from collections import deque

processes = [
    ["P1", 0, 5],
    ["P2", 1, 3],
    ["P3", 2, 8],
    ["P4", 3, 6]
]

queue = deque()
remaining = {p[0]: p[2] for p in processes}
completed = {}
added = set()

time = 0
total_wt = 0
total_tat = 0
quantum = 2

print("Round Robin Scheduling")

while len(completed) < 4:
    for p in processes:
        if p[1] <= time and p[0] not in added:
            queue.append(p)
            added.add(p[0])

    if not queue:
        time += 1
        continue

    p = queue.popleft()
    name, at, bt = p

    run = min(quantum, remaining[name])
    time += run
    remaining[name] -= run

    for x in processes:
        if x[1] <= time and x[0] not in added:
            queue.append(x)
            added.add(x[0])

    if remaining[name] > 0:
        queue.append(p)
    else:
        completed[name] = time

for name, at, bt in processes:
    tat = completed[name] - at
    wt = tat - bt

    total_wt += wt
    total_tat += tat

    print(name, "WT:", wt, "TAT:", tat)

print("Average WT:", total_wt / 4)
print("Average TAT:", total_tat / 4)