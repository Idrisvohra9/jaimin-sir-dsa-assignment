def best_movie_pair(durations, time_limit):
    durations.sort()
    l, r = 0, len(durations) - 1
    best_sum = 0
    best_pair = ()
    i = 1
    while l < r:
        curr_sum = durations[l] + durations[r]
        if curr_sum < time_limit and curr_sum > best_sum:
            best_sum = curr_sum
            best_pair = (durations[l], durations[r])

        print(f"In iteration no. {i}", (durations[l], durations[r]), curr_sum)
        i += 1
        
        if curr_sum < time_limit:
            l += 1
        else:
            r -= 1
    return best_pair, best_sum


# Example:
durations = [90, 85, 120, 150, 200, 110]
T = 250
print(best_movie_pair(durations, T))
