def run():
    from src.models import Exercise, ExerciseLog, Workout
    from src.services.storage import save_data, load_data

    exercises, workouts = load_data()
    current_workout = None

    while True:

        print("\n==============================")
        print("           FITTRACK")
        print("==============================")
        print("1. Add exercise")
        print("2. View exercises")
        print("3. Create workout")
        print("4. Record exercise")
        print("5. View workout history")
        print("6. View statistics")
        print("7. Exit")

        choice = input("\nChoose an option: ")

        if choice == "1":

            name = input("Exercise name: ")
            muscle_group = input("Muscle group: ")
            equipment = input("Equipment: ")

            if name.strip() == "":
                print("Exercise name cannot be empty.")

            else:
                exercise = Exercise(name, muscle_group, equipment)
                exercises.append(exercise)

                save_data(exercises, workouts)

                print("Exercise added successfully.")

        elif choice == "2":

            if len(exercises) == 0:
                print("No exercises available.")

            else:
                print("\nExercise Library:")

                for exercise in exercises:
                    exercise.show()

        elif choice == "3":

            date = input("Enter workout date (DD-MM-YYYY): ")

            current_workout = Workout(date)
            workouts.append(current_workout)

            save_data(exercises, workouts)

            print("Workout created successfully.")

        elif choice == "4":

            if current_workout is None:
                print("Create a workout first.")

            elif len(exercises) == 0:
                print("Add an exercise first.")

            else:
                print("\nAvailable Exercises:")

                for i in range(len(exercises)):
                    print(i + 1, exercises[i].name)

                try:
                    number = int(input("Choose exercise number: "))

                    if number < 1 or number > len(exercises):
                        print("Invalid exercise number.")

                    else:
                        sets = int(input("Number of sets: "))
                        reps = int(input("Number of reps: "))
                        weight = float(input("Weight in kg: "))

                        chosen_exercise = exercises[number - 1]

                        log = ExerciseLog(
                            chosen_exercise, sets, reps, weight
                        )

                        current_workout.add_log(log)

                        save_data(exercises, workouts)

                        print("Exercise recorded successfully.")

                except ValueError as error:
                    print("Invalid input:", error)

        elif choice == "5":

            if len(workouts) == 0:
                print("No workouts recorded.")

            else:
                print("\nWorkout History:")

                for workout in workouts:
                    workout.show()

        elif choice == "6":

            total_logs = 0

            for workout in workouts:
                total_logs += len(workout.logs)

            print("\n===== STATISTICS =====")
            print("Available exercises:", len(exercises))
            print("Total workouts:", len(workouts))
            print("Total exercise records:", total_logs)

        elif choice == "7":

            print("Thank you for using FitTrack!")
            break

        else:
            print("Invalid option. Please try again.")
