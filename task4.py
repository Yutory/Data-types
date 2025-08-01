"""
Task 4: Tech Conference Registration
The Jos Tech Conference registered participants under ticket categories:

participants = {"VIP": "Alice", "Regular": "Bob", "Student": "Charlie"}

During the first day:
- A "Guest" participant named "Daisy" joined.
- The "Student" participant canceled their registration.
- The organizers created a record for the day before removing the most recently added participant from the live system.
"""

participants = {"VIP": "Alice", "Regular": "Bob", "Student": "Charlie"}
participants.update({"Guest":"Daisy"})
print("\n first_record: ",participants)
participants.pop("Student")
print("\n second_Record:",participants)
finally_remove = participants.popitem()
print("\n final_participants_snapshot:",participants ) 

