# Prints out count for each language
import csv

with open("favorites.csv", "r") as file:

    reader = csv.DictReader(file) # returns a dictionary

    next(reader) # Skip the header

    counts = {}

    for row in reader:
        favorite = row["language"]
        if favorite in counts:
            counts[favorite] += 1
        else:
            counts[favorite] = 1
        
for favorite in counts:
    print(favorite, counts[favorite])


"""
Terminal Output
$ python3 favorites3.py
Scratch: 24
C: 58
Python: 189
$
    """