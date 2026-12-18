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
