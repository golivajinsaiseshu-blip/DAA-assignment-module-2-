def permutations(cities):
    if len(cities) == 0:
        return [[]]
    result = []
    for i in range(len(cities)):
        rest = cities[:i] + cities[i+1:]
        for p in permutations(rest):
            result.append([cities[i]] + p)
    return result

distances = [
   [0, 12, 10, 19, 8],
    [12, 0, 3, 7, 2],
    [10, 3, 0, 6, 20],
    [19, 7, 6, 0, 4],
    [8, 2, 20, 4, 0]
]

cities = [0, 1, 2, 3, 4]
paths = permutations(cities)
min_cost = float('inf')
best_path = None

for p in paths:
    cost = 0
    for i in range(len(p) - 1):
        cost =cost+ distances[p[i]][p[i+1]]
    cost =cost+ distances[p[-1]][p[0]] 
    if cost < min_cost:
        min_cost = cost
        best_path = p

print("Best Path:", best_path, "Cost:", min_cost)