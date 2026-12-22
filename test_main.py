import json 
import unittest
from main import optimize_reservations

class TestOptimizer(unittest.TestCase):

    def test_sample(self):
        with open("reservations.json", 'r') as file:
            reservations = json.load(file)

        priority, accepted = optimize_reservations(reservations)

        self.assertEqual(priority, 150)
        self.assertEqual(len(accepted), 3)

    def test_empty(self):
        priority, accepted = optimize_reservations([])

        self.assertEqual(priority, 0)
        self.assertEqual(accepted, [])


    def test_overlapping(self):
        reservations = [
            {"start": 9, "end": 12, "priority": 20},
            {"start": 10, "end": 13, "priority": 50}
        ]

        priority, accepted = optimize_reservations(reservations)

        self.assertEqual(priority, 50)
        self.assertEqual(len(accepted), 1)





