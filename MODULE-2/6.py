def get_combinations(data, r):
    if r == 0:
        return [[]]
    if len(data) < r:
        return []
    
    result = []
    for i in range(len(data)):
        current = data[i]
        remaining = data[i+1:]
        for c in get_combinations(remaining, r-1):
            result.append([current] + c)
    return result

weights = [1, 4, 3, 5, 7, 6]
values  = [2, 8, 6, 9, 12, 11]
capacity = 14
n = len(weights)

b_value = 0
b_comb = []

for r in range(1, n+1):
    combinations = get_combinations(list(range(n)), r)
    for c in combinations:
        weight = sum(weights[i] for i in c)
        value = sum(values[i] for i in c)
        if weight <= capacity and value > b_value:
            b_value = value
            b_comb = c

print("Best Value:", b_value)
print("Selected Items:", b_comb)
