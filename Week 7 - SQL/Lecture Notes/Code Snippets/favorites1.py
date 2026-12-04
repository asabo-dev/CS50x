# Prints a row from a csv file
import csv

with open("favorites.csv", "r") as file:

    reader = csv.reader(file)

    next(reader) # Skip the header

    for row in reader:
        
        print(row[1]) # Prints out the second row in csv file