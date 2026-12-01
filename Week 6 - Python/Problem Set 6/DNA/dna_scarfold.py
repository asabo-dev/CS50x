# Scarfold for Problem Set 6 dna.py

import sys
import csv


def main():

    # Check for command-line usage
    if len(sys.argv) != 3:
        sys.exit("Usage: dna.py csv_file text_file")

    # TODO: Read DNA sequence file into a variable
    sequence = get_sequence()

    # TODO: Read database file into a variable
    subsequences = get_subsequence()

    # TODO: Find longest match of each subsequence in DNA sequence
    results = {}

    for subsequence in subsequences:
        longest_run = longest_match(sequence, subsequence)
        results[subsequence] = longest_run

    # TODO: Check database for matching profiles
    matching_profile(results)


def get_sequence():
    """Read DNA sequence file into a variable"""

    with open(sys.argv[2], "r") as text_file:
        sequence = text_file.read()

        return sequence


def get_subsequence():
    """Obtain the sequence of subsequences from csv file"""

    subsequences = []

    # Read database file into a variable
    with open(sys.argv[1], "r") as csv_file:
        str_counts = csv.DictReader(csv_file)

        # Obtain subsequence from  str_counts.fieldnames
        for subsequence in str_counts.fieldnames:
            if subsequence == "name":
                continue

            subsequences.append(subsequence)

    return subsequences


def longest_match(sequence, subsequence):
    """Returns length of longest run of subsequence in sequence."""

    # Initialize variables
    longest_run = 0
    subsequence_length = len(subsequence)
    sequence_length = len(sequence)

    # Check each character in sequence for most consecutive runs of subsequence
    for i in range(sequence_length):

        # Initialize count of consecutive runs
        count = 0

        # Check for a subsequence match in a "su subsequenceing" (a subset of characters) within sequence
        # If a match, move su subsequenceing to next potential match in sequence
        # Continue moving su subsequenceing and checking for matches until out of consecutive matches
        while True:

            # Adjust su subsequenceing start and end
            start = i + count * subsequence_length
            end = start + subsequence_length

            # If there is a match in the su subsequenceing
            if sequence[start:end] == subsequence:
                count += 1
            
            # If there is no match in the su subsequenceing
            else:
                break
        
        # Update most consecutive matches found
        longest_run = max(longest_run, count)

    # After checking for runs at each character in sequence, return longest run found
    return longest_run


def matching_profile(results):
    """Check database for matching profiles"""

    with open(sys.argv[1], "r") as csv_file:
        str_counts = csv.DictReader(csv_file)

        # Iterate over each person in csv_file
        for row in str_counts:
            # Compare each STR count against the person's profile
            for subsequence, count in results.items():
                # Convert STR count to an integer for comparison
                if count != int(row[subsequence]):
                    break

            else:
                print(row["name"])
                return

        print("No match")


if __name__ == "__main__":
    main()
