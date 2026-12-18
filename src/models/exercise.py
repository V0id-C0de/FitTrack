class Exercise:
    def __init__(self, name, muscle_group, equipment):
        self.name = name
        self.muscle_group = muscle_group
        self.equipment = equipment

    def show(self):
        print(self.name, "-", self.muscle_group, "-", self.equipment)
