def get_permutations(values):
    if len(values) == 0:
        return [[]]
    
    result = []
    for i in range(len(values)):
        remaining_items = values[:i] + values[i + 1:]
        for p in get_permutations(remaining_items):
            result.append([values[i]] + p)
    return result

data = [2, 4, 6]
result = get_permutations(data)

print("All possible permutations:")
for item in result:
    print(item)
