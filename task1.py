"""
Task 1: Music Concert Ticketing System
During the Jos Summer Music Concert, ticket sales were recorded as follows:

tickets = {"VIP": 50, "Regular": 150, "Student": 75}

Later in the day:
- A new "Backstage" experience with 10 tickets was introduced.
- The "Student" category sold out completely.
- The team wanted to keep a record of the day’s sales before preparing for next week’s concert.
"""

#first_ticket_sales 
tickets = {"VIP": 50, "Regular": 150, "Student": 75}
# Update 1: Add new "Backstage" experience 
tickets["Backstage"] = 10

# update2: category sold out
tickets["Student"] = 75

# end_state_for_the_day sales 
print("Today's ticket sales record:")
for category, count in tickets.items():
    print(f"{category}: {count} tickets")

