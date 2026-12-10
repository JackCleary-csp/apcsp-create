
differentials = []


def calculate_differential(score, course_rating, slope):

    differential = (score - course_rating) * 113 / slope
    return round(differential, 1)


def calculate_handicap(diff_list):

    if len(diff_list) < 3:
        return None

    recent = diff_list[-20:]
    sorted_diffs = sorted(recent)

    rounds = len(recent)
    adjustment = 0
    if rounds == 3:
        count = 1
        adjustment = -2.0
    elif rounds == 4:
        count = 1
        adjustment = -1.0
    elif rounds == 5:
        count = 1
    elif rounds == 6:
        count = 2
        adjustment = -1.0
    elif rounds <= 8:
        count = 2
    elif rounds <= 11:
        count = 3
    elif rounds <= 14:
        count = 4
    elif rounds <= 16:
        count = 5
    elif rounds <= 18:
        count = 6
    elif rounds == 19:
        count = 7
    else:
        count = 8

    total = 0
    for i in range(count):
        total = total + sorted_diffs[i]

    handicap = (total / count + adjustment)
    return round(handicap, 1)


def main():
    print("=== Golf Handicap Tracker ===")
    choice = ""

    while choice != "4":
        print()
        print("1. Add a round")
        print("2. View handicap")
        print("3. View all rounds")
        print("4. Quit")
        choice = input("Choose an option: ")

        if choice == "1":
            # Input from the user
            score = int(input("Score: "))
            course_rating = float(input("Course rating (ex: 71.2): "))
            slope = int(input("Slope rating (ex: 125): "))

            diff = calculate_differential(score, course_rating, slope)
            differentials.append(diff)
            print("Round added! Score differential:", diff)

        elif choice == "2":
            handicap = calculate_handicap(differentials)
            if handicap is None:
                print("You need at least 3 rounds. Rounds entered:", len(differentials))
            elif handicap < 0:
                print("Your handicap index is:, +" + str(abs(handicap)))
            else:
               print("Your handicap index is:", handicap)

        elif choice == "3":
            if len(differentials) == 0:
                print("No rounds entered yet.")
            else:
                for i in range(len(differentials)):
                    print("Round", i + 1, "- differential:", differentials[i])

        elif choice == "4":
            print("Goodbye!")

        else:
            print("Invalid choice, try again.")


main()
