import json
from bisect import bisect_right
from operator import itemgetter

def optimize_reservations(reservations):
    # sort reservations by their end times

    reservations = sorted( reservations, key=itemgetter("end"))
    n = len(reservations)

    end_times = []

    for reservation in reservations:
        end_times.append(reservation["end"])

    dp = [0] * (n+1)

    for i in range(n):
        #find how many earlier reservations end before or at this start time
        prev = bisect_right(end_times, reservations[i]["start"], 0,i)

        #compare accepting the reserv against skipping it
        include = reservations[i]["priority"] + dp[prev]
        exclude = dp[i]

        dp[i+1] = max(include, exclude)

    return dp[n]









if __name__ == "__main__":
    with open("reservations.json","r") as file:
        reservations = json.load(file)

    print("Maximum priority:", optimize_reservations(reservations))

