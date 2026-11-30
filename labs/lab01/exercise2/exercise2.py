# Lab 01 Exercise 2: Camping Logistics
import math
def calculate_tent_cost(participants, tent_capacity, tent_price):
    total_cost = math.ceil((participants/tent_capacity)*tent_price)
    return total_cost

