def best_movies_trio(durations, time_limit):
    durations.sort()
    best_sum = 0
    best_trio = ()
    n = len(durations)
    for i in range(n - 2):
        l, r = i + 1, n - 1
        while l < r:
            curr_sum = durations[i] + durations[l] + durations[r]
            if curr_sum < time_limit and curr_sum > best_sum:
                best_sum = curr_sum
                best_trio = (durations[i], durations[l], durations[r])
            if curr_sum < time_limit:
                l += 1
            else:
                r -= 1
    return best_trio, best_sum


# Example:
durations = [90, 85, 120, 150, 200, 110]
T = 300
print(best_movies_trio(durations, T))
