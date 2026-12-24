# GPU Reservation Optimizer

**Author:** Khalid Muse 
**Course:** CSCI 4041 - Algorithms and Data Structures 
**Assignment:** Coding Problem 2

Project Overview

This project is to develop a program that will decide which GPU reservation requests (with given start/end times and a priority score) to accept.

It is possible that several engineers will require use of the GPU(s) and so reservation requests may conflict. The program seeks to find a set of reservation requests to accept such that no two are simultaneous and the sum of their priority scores is maximised.

I have chosen to implement this using Weighted Interval Scheduling (with dynamic programming and binary search).

Technologies Used

- Python 3
- JSON
- Git and GitHub
- Python unittest library
- Python bisect library

Development Blog

# Development Session 1 - Project Setup and Dynamic Programming

First I set up a GitHub repository to host the code and other files associated with this project. I then created a JSON file with the following five GPU reservation requests; train a model, fine-tune a model, run an inference, benchmark and finally evaluate a model.

A reservation request has a name, start time, end time and priority score. I have used JSON to allow the reservation request(s) to be edited easily by the user, without needing to change the program.

It is clear that we cannot simply choose the reservation request with the highest priority score, and so on. A number of smaller (by duration) reservation requests may have a higher aggregate priority than a single, large reservation request.

So I sorted the reservation requests according to their end times into a list, creating a second list of end times to allow me to use binary search.

I also created a list to hold the results of the dynamic programming step.

For every reservation, the program evaluates the following two alternatives:

- takes the priority of that reservation into account, adding it to the best set of compatible reservations that finish before it.
- ignores the reservation, and so the value carried forward from the previous step.

The maximum of these two values is stored in the DP table.

In my first attempt, the program output that the highest priority was 190 (rather than 150) and I traced through the dynamic programming list and the indexing. Having fixed this, the program now correctly outputs 150.

**Observations**

- As described above, sorting the reservations allows us to quickly find previous (in time) compatible reservations.
- The dynamic programming step ensures that we do not recompute values.
- Using binary search allows us to find the latest compatible reservation quickly.
- Picking the highest priority reservation may not give the optimal result.

**Next Steps**

In my next session I will update the program to return the reservations that are selected, and test.

# Development Session 2 - Schedule Reconstruction and Testing

Once I had the above algorithm working, I realized I'd need to return the reservations that make up the maximum priority value, rather than just the value itself.

I therefore extended the above function to return the list of reservations, by backtracking through the dynamic programming array.

If (current_value!= previous_value), then the reservation in question must have been accepted as part of an optimal solution, so I append it to the list of accepted reservations, and then use binary search to find the compatible subset of reservations before the one I just accepted.

If the values are the same, then I can skip the reservation and still get the maximum possible value.

Finally I reverse the list of accepted reservations (since they come out in reverse order from the algorithm) so that the calling program can display them in the correct order.

I also modify the calling program to show not just the maximum priority, but also the reservations which make up this maximum.

I then write three unit tests of the method; one using the example data, one with no reservations and one with overlapping reservations.

In doing so I introduce an error in one of the test methods: I misspell assertEqual as asertEqual, resulting in an AttributeError. Once I fix this, all three unit tests pass.

**Observations**

- The dynamic programming array can be used to recover the original set of decisions, without having to save every partial schedule.
- Note that a reservation may finish at the same time another begins, in which case they can be scheduled in the same device.
- Empty sets of reservations and overlapping requests should also be tested.
- Returning the set of chosen reservations is more useful than returning only the maximum priority.

# Development Session 3 - Final Documentation and Review

I also wrote the user reference documentation for the program, describing how a user can change the set of reservation requests and re-run the program.

The program as it stands will only schedule reservations on one GPU. If we needed to support several GPUs, or accept reservation requests as they arrive, we would need to rethink the problem and re-implement the solution.

The program outputs the highest priority and the reservations that were taken. For the sample data the highest priority will be 150.

User Reference Guide

# Requirements

- Python 3
- No external libraries are required.

# How to Run

From a terminal in the home directory of the project, type:

python3 main.py

It will read the reservations from the reservations.json file and print the optimal schedule.

# Reservation Data

The reservation requests should be written in a file reservations.json. Each reservation has the following fields

- name: Name or other description of the reservation.
- start: The requested start time.
- end: The requested end time.
- priority: A value to indicate the priority of the reservation.

A user can edit this file to insert, delete and/or modify reservation requests.

The program will assume that the start and finish times for each reservation are sensible (the start time is before the finish time) and that there is only one GPU.

# Example Input

| Reservation | Start | End | Priority |
|---|---:|---:|---:|
| Model Training | 9 | 12 | 50 |
| Fine-Tuning | 10 | 13 | 10 |
| Inference | 12 | 14 | 40 |
| Benchmarking | 12 | 15 | 70 |
| Model Evaluation | 15 | 17 | 30 |

# Example Output

Maximum priority: 150

Accepted reservations:

- Model Training: 9 - 12
- Benchmarking: 12 - 15
- Model Evaluation: 15 - 17

The three reservations don't overlap and have a combined priority of 150.

# Algorithm Complexity

- Sorting reservations: O(n log n)
- Finding all compatible reservations using binary search: log n for each reservation
- Solving the dynamic program and recovering the solution: n log n
- Overall time complexity: O(n log n)
- Overall space complexity: O(n)

where n = number of requests for reservations.

# Testing

To run the unit tests, enter:

python3 -m unittest test_main.py -v

The three unit tests verify:

- The maximum priority and the number of reservations accepted for the example data.
- The expected result given no reservations are specified.
- In case of overlapping reservations, the one with the higher priority should be accepted.

All three unit tests passed successfully.

# GitHub Repository

https://github.com/KhalidMuse45/gpu_reservation_optimizer
