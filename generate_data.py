
import json
import random

localities = ["Downtown", "Midtown", "Uptown", "Suburbia", "Riverside", "Green Valley", "Mountain View", "Oceanfront", "Eastside", "Westside"]
floors = ["Ground", "1st", "2nd", "3rd", "4th", "5th", "Top Floor", "Penthouse"]

listings = []
number_of_listings = 100;
for _ in range(number_of_listings):
    listing = {
        "id": random.randint(1, number_of_listings),
        "locality": random.choice(localities),
        "price": random.randint(100000, 2000000),
        "size_sqft": random.randint(500, 5000),
        "rooms": random.randint(1, 7),
        "bathrooms": random.randint(1, 5),
        "floor": random.choice(floors)
    }
    listings.append(listing)

with open('listings2.json', 'w') as f:
    json.dump(listings, f, indent=2)

print("Successfully generated 1000 house listings in listings.json")
