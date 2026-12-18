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
