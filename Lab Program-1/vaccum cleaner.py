rooms = {"A": "Clean", "B": "Dirty"}

for room in rooms:
    if rooms[room] == "Dirty":
        print("Room", room, "is dirty")
        print("Cleaning Room", room)
        rooms[room] = "Clean"
    else:
        print("Room", room, "is already clean")

    if room == "A":
        print("Move Right to Room B")

print("Both rooms are clean")