def best_window_for_movies(durations, T):
    left, total = 0, 0
    max_len, best_window = 0, (0, -1)
    u = 1
    for right in range(len(durations)):
        total += durations[right]
        print(f"In iteration no. {u}", total, durations[right], durations[left])
        u += 1
        while total > T:
            total -= durations[left]
            left += 1

        if right - left + 1 > max_len: # 1 > 0 -> true
            max_len = right - left + 1
            best_window = (left, right)

    if max_len == 0:
        return [], 0
    start, end = best_window
    return durations[start : end + 1], max_len


# Example
durations = [90, 85, 120, 150, 200, 110]
T = 300
print(best_window_for_movies(durations, T))
# e.g. -> ([90, 85], 2)
