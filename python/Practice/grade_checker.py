score = input("Enter your score: ")

if score.isnumeric(): #checks for negetive numbers and non-numeric values
    score = int(score)
    if score >100 or score < 0:
        print("Invalid input. Please enter a score between 0 and 100.")
    elif score >= 90:
        print("Grade: A")
    elif score >= 80:
        print("Grade: B")
    elif score >= 70:
        print("Grade: C")
    elif score >= 60:
        print("Grade: D")
    else:
        print("Grade: F")
else:
    print("Invalid input. Please enter a numeric score.")
