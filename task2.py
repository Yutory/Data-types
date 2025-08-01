"""
Task 2: Airport Luggage Tracker
At Jos Airport, the luggage department tracked passengers and their luggage weights:

luggage = [("Alice", 23),( "Bob", 18), ("Charlie", 25)]

- you need to map each user to its corresponding luggage weight value.

Before the flight took off:
- A late passenger "Daisy" checked in with 20kg of luggage.
- Bob’s luggage went missing.
- The staff prepared a daily report before resetting for the next flight.
"""
luggage = [("Alice", 23), ("Bob", 18), ("Charlie", 25)]
luggage_dict = dict(luggage)
luggage_dict["Daisy"] = 20
luggage_dict.pop("Bob", None)  
print("Daily Luggage Report:")
for passenger, weight in luggage_dict.items():
    print(f"{passenger}: {weight}kg")
#firstluggage data
luggage = [("Alice", 23), ("Bob", 18), ("Charlie", 25)]

#connect each user to their luggage weight
luggage_dict = dict(luggage)

# Daisy checks in with 20kg
luggage_dict["Daisy"] = 20

# Bob's luggage went missing
luggage_dict.pop("Bob", None)

# Daily report
print("Daily Luggage Report:")
for passenger, weight in luggage_dict.items():
    print(f"{passenger}: {weight}kg")

