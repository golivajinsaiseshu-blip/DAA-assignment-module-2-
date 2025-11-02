import math
def distance(a, b):
    return math.sqrt((a[0] - b[0])**2 + (a[1] - b[1])**2)

def brute_check(points):
    min_distance = float('inf')
    best_pair = None
    for i in range(len(points)):
        for j in range(i + 1, len(points)):
            d = distance(points[i], points[j])
            if d < min_distance:
                min_distance = d
                best_pair = (points[i], points[j])
    return min_distance, best_pair

def get_closestpair(points):
    if len(points) <= 3:
        return brute_check(points)

    mid = len(points) // 2
    lh = points[:mid]
    rh = points[mid:]

    l_dist, l_pair = get_closestpair(lh)
    r_dist, r_pair = get_closestpair(rh)

    if l_dist < r_dist:
        min_d = l_dist
        closest_pair = l_pair
    else:
        min_d = r_dist
        closest_pair = r_pair

    mid_x = points[mid][0]
    mid_region = []
    for p in points:
        if abs(p[0] - mid_x) < min_d:
            mid_region.append(p)

    mid_region.sort(key=lambda x: x[1])

    for i in range(len(mid_region)):
        for j in range(i + 1, min(i + 7, len(mid_region))):
            d = distance(mid_region[i], mid_region[j])
            if d < min_d:
                min_d = d
                closest_pair = (mid_region[i], mid_region[j])

    return min_d, closest_pair



p = [(1, 5), (10, 8), (4, 4), (7, 2), (12, 14), (9, 6)]
p.sort()
min_d, closest = get_closestpair(p)
print("Closest Points:", closest)
print("Minimum Distance:", min_d)
