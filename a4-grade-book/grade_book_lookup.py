# FILE HEADER
# =========================================================
# ITSS 3311 - Assignment 4: Student Grade Book Lookup
# Date: 2026-09-21
# File: grade_book_lookup.py
#
# Description:
# Looks up a student in a grade book dictionary. If found,
# reports stats. If not found, offers to add the student.
# Uses: dictionaries, lists, sum(), len(), max(), sorted()
# =========================================================

# Step 1: Set Up the Grade Book
# Each value is a list of at least three quiz scores.
gradebook = {
    "Student A": [82, 90, 74],
    "Student B": [71, 83, 89],
    "Student C": [93, 86, 97],
}

# Step 2: Ask for a Name and Check the Dictionary
name = input("Enter a student's name: ")

if name in gradebook:
    scores = gradebook[name]
    # Step 3: If the Student Is Found
    average = sum(scores) / len(scores)
    highest = max(scores)
    above_count = 0
    for s in scores:
        if s > average:
            above_count = above_count + 1
    sorted_scores = sorted(scores, reverse=True)
    print(f"{name}: {scores}")
    print(f"  Average: {average:.2f}")
    print(f"  Highest: {highest}")
    print(f"  Scores above average: {above_count}")
    print(f"  Sorted (highest to lowest): {sorted_scores}")
else:
    # Step 4: If the Student Is NOT Found
    print(f"{name} is not in the grade book.")
    choice = input(f"Would you like to add {name}? Enter Y or N: ")
    if choice.upper() == "Y":
        raw_scores = input(f"Enter {name}'s scores, separated by commas: ")
        scores = []
        # split() produces strings, so convert each piece before doing math.
        for piece in raw_scores.split(","):
            scores.append(int(piece.strip()))
        gradebook[name] = scores
        print(name, "added!")
        average = sum(scores) / len(scores)
        highest = max(scores)
        above_count = 0
        for s in scores:
            if s > average:
                above_count = above_count + 1
        sorted_scores = sorted(scores, reverse=True)
        print(f"{name}: {scores}")
        print(f"  Average: {average:.2f}")
        print(f"  Highest: {highest}")
        print(f"  Scores above average: {above_count}")
        print(f"  Sorted (highest to lowest): {sorted_scores}")
