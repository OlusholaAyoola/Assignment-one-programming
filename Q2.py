#initialise empty variables
mark_one = 0
mark_two =  0
mark_three = 0
avg_mark = 0

# Attempt to read and process three scores
try:
    # Get three scores from the user
    mark_one = int(input("Score 1 of 3: "))
    mark_two = int(input("Score 2 of 3: "))
    mark_three = int(input("Score 3 of 3: "))

    # Validate that all scores are within acceptable range
    valid = True
    if mark_one < 0 or mark_one > 100:
        valid = False
    if mark_two < 0 or mark_two > 100:
        valid = False
    if mark_three < 0 or mark_three > 100:
        valid = False

    # Process based on validation result
    if valid == False:
        print("Scores must be between 0 and 100.")
    else:
        # Calculate the average
        avg_mark = (mark_one + mark_two + mark_three) / 3

        # Display individual scores and average
        print("")
        print("First Score  =", mark_one)
        print("Second Score =", mark_two)
        print("Third Score  =", mark_three)
        print("")
        print("Average =", avg_mark)

except ValueError:
    print("Invalid entry. Please type numbers only.")