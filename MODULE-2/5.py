weights = [1, 4, 3, 5, 7, 6]
values  = [2, 8, 6, 9, 12, 11]
capacity = 14
n = len(weights)
value = 0
comb = None

for i in range(1 << n):  
    total_weight = total_value = 0
    for j in range(n):
        if i & (1 << j):  
            total_weight += weights[j]
            total_value += values[j]
    if total_weight <= capacity and total_value > value:
        value = total_value
        comb = i

print("Best value:", value)

print("Selected items:", end=" ")
for j in range(n):
    if comb & (1 << j):
        print(j, end=" ")
