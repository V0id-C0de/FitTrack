class Exercise:
    def __init__(self, name, muscle_group, equipment):
        self.name = name
        self.muscle_group = muscle_group
        self.equipment = equipment

    def show(self):
        print(self.name, "-", self.muscle_group, "-", self.equipment)


class ExerciseLog:
    def __init__(self, exercise, sets, reps, weight):
        self.exercise = exercise
        self.sets = sets
        self.reps = reps
        self.weight = weight

    def show(self):
        print(self.exercise.name, "-", self.sets, "x", self.reps, "at", self.weight, "kg")


class Workout:
    def __init__(self, date):
        self.date = date
        self.logs = []

    def add_log(self, log):
        self.logs.append(log)

    def show(self):
        print("Workout on", self.date)
        for log in self.logs:
            print("  ", end="")
            log.show()