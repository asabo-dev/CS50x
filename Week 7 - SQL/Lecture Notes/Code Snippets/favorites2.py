# Use DictReader to make program more robust
# Resilient against changes in file structure
import csv

with open("favorites.csv", "r") as file:

    reader = csv.DictReader(file) # returns a dictionary

    next(reader) # Skip the header

    for row in reader:
        favorite = row["language"]
        print(favorite) # Prints out the second row in csv file