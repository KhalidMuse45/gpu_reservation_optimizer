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

    #work backard to recover the optimla reservations
    accepted = []
    i = n

    while i > 0:
        if dp[i] != dp[i-1]:
            reservation = reservations[i-1]
            accepted.append(reservation)

            i = bisect_right(end_times, reservation["start"], 0, i -1)
        else:
            i -= 1

    accepted.reverse()

    return dp[n], accepted









if __name__ == "__main__":
    with open("reservations.json","r") as file:
        reservations = json.load(file)

        priority, accepted = optimize_reservations(reservations)

    print("Maximum priority:", priority)
    print("\nAccepted reservations:")

    for reservation in accepted:
        print(reservation["name"], reservation["start"],
              "-", reservation["end"])

