import os
import requests
from dotenv import load_dotenv

load_dotenv()
# The environment variable must be present in the .env file
tmdb_token = os.getenv("TMDB_API_KEY")
# print(tmdb_token)

headers = {
    "accept": "application/json",
    "Authorization": f"Bearer {tmdb_token}",
}


# Comments are done for my own understanding of the code
def fetch_trending_movies(count=10):
    url = "https://api.themoviedb.org/3/discover/movie?include_adult=false&include_video=false&language=en-US&page=1&sort_by=start_date.asc"
    try:
        r = requests.get(url, headers=headers, timeout=5)
        r.raise_for_status()  # Raise exception for 4XX/5XX responses
        data = r.json()
        return [
            {"id": m["id"], "title": m["title"]} for m in data.get("results", [])[:count]
        ]
    except requests.exceptions.RequestException as e:
        print(f"Error fetching trending movies: {e}")
        return []
    except ValueError as e:
        print(f"Error parsing JSON response: {e}")
        return []


def get_movie_details(movie_id):
    url = f"https://api.themoviedb.org/3/movie/{movie_id}?language=en-US"
    r = requests.get(url, headers=headers, timeout=5)
    data = r.json()
    return {
        "runtime": data.get("runtime", 0) or 0,
    }


# Two Pointer Algorithm
# 1. Sort the durations with their original indices
# 2. Use two pointers (left and right) to find the best pair of movies
# 3. If sum <= limit, move left pointer right to try larger durations
# 4. If sum > limit, move right pointer left to reduce the sum
# 5. Keep track of the best valid combination found
def best_two(durations, limit):
    ids = sorted([(durations[i], i) for i in range(len(durations))])
    l, r = 0, len(ids) - 1
    best = 0
    pair = (-1, -1)
    while l < r:
        s = ids[l][0] + ids[r][0]
        if s <= limit and s > best:
            best = s
            pair = (ids[l][1], ids[r][1])
        if s > limit:
            r -= 1
        else:
            l += 1
    return pair


# Three Pointer Algorithm
# 1. Sort the durations with their original indices
# 2. Fix the first movie, then use two pointers for the other two movies
# 3. For each fixed movie, find the best combination of three that fits the limit
# 4. Adjust pointers based on whether sum is greater or less than limit
# 5. Track the best valid combination of three movies
def best_three(durations, limit):
    ids = sorted([(durations[i], i) for i in range(len(durations))])
    best = 0
    trip = (-1, -1, -1)
    for i in range(len(ids) - 2):
        l, r = i + 1, len(ids) - 1
        while l < r:
            s = ids[i][0] + ids[l][0] + ids[r][0]
            if s <= limit and s > best:
                best = s
                trip = (ids[i][1], ids[l][1], ids[r][1])
            if s > limit:
                r -= 1
            else:
                l += 1
    return trip


# Sliding Window Algorithm
# 1. Use a window (left to right pointers) to track consecutive movies
# 2. Expand window by adding movies (moving right pointer)
# 3. If total duration exceeds limit, move left pointer
# 4. Keep track of the longest sequence that fits within the time limit
# 5. Return the sequence with maximum number of movies
def max_sequence(durations, limit):
    l = 0
    total = 0
    best_len = 0
    best_ids = []
    for r in range(len(durations)):
        total += durations[r]
        while total > limit:
            total -= durations[l]
            l += 1
        if r - l + 1 > best_len:
            best_len = r - l + 1
            best_ids = list(range(l, r + 1))
    return best_ids


def main():
    print("Fetching movies...")
    # Total number of movies to fetch
    n = 10
    # Total time limit in minutes
    time_limit = 300

    movies = fetch_trending_movies(n)

    print("Fetching movie details...")
    details = [get_movie_details(m["id"]) for m in movies]

    durations = [d["runtime"] for d in details]

    two = best_two(durations, time_limit)
    three = best_three(durations, time_limit)
    sequence = max_sequence(durations, time_limit)

    def titles_of(ids):
        return [movies[i]["title"] for i in ids if i != -1]

    print(
        f"\n--- Movie Suggestions based on the time duration of {round(time_limit/60, 2)} hours ---"
    )
    print("Best 2 Movies Matches:", titles_of(two))
    print("Best 3 Movies Matches:", titles_of(three))
    print("Longest Sequence Movies Matches:", titles_of(sequence))
    print("-------------------------------------------------------")


if __name__ == "__main__":
    main()
