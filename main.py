from models import Exercise, ExerciseLog, Workout

exercises = []
workouts = []
current_workout = None

while True:
    print()
    print("1. Add exercise")
    print("2. View exercises")
    print("3. Create workout")
    print("4. Record sets in workout")
    print("5. View workouts")
    print("6. Exit")
    choice = input("Choose: ")

    if choice == "1":
        name = input("Name: ")
        muscle_group = input("Muscle group: ")
        equipment = input("Equipment: ")
        exercises.append(Exercise(name, muscle_group, equipment))

    elif choice == "2":
        for exercise in exercises:
            exercise.show()

    elif choice == "3":
        date = input("Date: ")
        current_workout = Workout(date)
        workouts.append(current_workout)
        print("Workout created.")

    elif choice == "4":
        if current_workout is None:
            print("Create a workout first.")
        else:
            for i in range(len(exercises)):
                print(i + 1, exercises[i].name)
            number = int(input("Exercise number: "))
            sets = int(input("Sets: "))
            reps = int(input("Reps: "))
            weight = float(input("Weight (kg): "))
            chosen = exercises[number - 1]
            current_workout.add_log(ExerciseLog(chosen, sets, reps, weight))

    elif choice == "5":
        for workout in workouts:
            workout.show()

    elif choice == "6":
        break