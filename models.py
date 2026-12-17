
class Exercise:
    def __init__(self, name, muscle_group, equipment):
        self.name = name
        self.muscle_group = muscle_group
        self.equipment = equipment

    def show(self):
        print(self.name, "-", self.muscle_group, "-", self.equipment)


class ExerciseLog:
    def __init__(self, exercise, sets, reps, weight):
        if sets <= 0 or reps <= 0:
            raise ValueError("Sets and reps must be positive.")

        if weight < 0:
            raise ValueError("Weight cannot be negative.")

        self.exercise = exercise
        self.sets = sets
        self.reps = reps
        self.weight = weight

    def show(self):
        print(self.exercise.name, "-", self.sets, "sets x",
              self.reps, "reps at", self.weight, "kg")


class Workout:
    def __init__(self, date):
        self.date = date
        self.logs = []

    def add_log(self, log):
        self.logs.append(log)

    def show(self):
        print("\nWorkout date:", self.date)

        for log in self.logs:
            log.show()
