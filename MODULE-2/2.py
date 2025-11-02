def get_combinations(data, r):
    if r == 0:
        return [[]]
    if len(data) < r:
        return []
    
    result = []
    for i in range(len(data)):
        current = data[i]
        remaining = data[i+1:]
        smaller_combos = get_combinations(remaining, r-1)
        for c in smaller_combos:
            result.append([current] + c)
    return result
data = [2, 4, 6]
r = 2
combinations = get_combinations(data, r)
print(f"All {r}-combinations are:")
for comb in combinations:
    print(comb)
