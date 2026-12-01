import csv
from sys import argv

if len(argv) == 3:
    csv_file = argv[1]
    text_file = argv[2]
    print("Valid")
else:
    print("Enter csv file and text file")