# GPU Reservation Optimizer
Coding Problem 2

## Overview

This program uses weighted interval scheduling to determine which
GPU reservations to accept while maximizing total priority and
avoiding overlapping reservations.

## Development Blog

### Session 1

I started by creating a JSON dataset containing five GPU reservation
requests with start times, end times, and priority scores.

I sorted the reservations by end time and used dynamic programming
to compare accepting or skipping each reservation. I used binary
search to find compatible previous reservations.

My initial implementation returned 190 instead of the expected 150.
After fixing the issue, the program returned the correct maximum
priority.

Time: O(n log n)
Space: O(n)

Next, I plan to retrieve the actual reservations that make up the
optimal schedule.