# Prints out count for each language
import csv

with open("favorites.csv", "r") as file:

    reader = csv.DictReader(file) # returns a dictionary

    counts = {} 

    for row in reader:
        favorite = row["language"]
        if favorite not in counts:
            counts[favorite] = 0
        counts[favorite] += 1

for favorite in counts:
    print(favorite, counts[favorite])


"""
Terminal Output
$ python3 favorites4.py
Python 189
Scratch 24
C 58
$ 
"""