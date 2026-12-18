
import json
from pathlib import Path

DATA_FILE = Path(__file__).resolve().parents[2] / "data.json"
from src.models import Exercise, ExerciseLog, Workout


def save_data(exercises, workouts):

    data = {
        "exercises": [],
        "workouts": []
    }

    for exercise in exercises:

        data["exercises"].append({
            "name": exercise.name,
            "muscle_group": exercise.muscle_group,
            "equipment": exercise.equipment
        })

    for workout in workouts:

        workout_data = {
            "date": workout.date,
            "logs": []
        }

        for log in workout.logs:

            workout_data["logs"].append({
                "exercise_index": exercises.index(log.exercise),
                "sets": log.sets,
                "reps": log.reps,
                "weight": log.weight
            })

        data["workouts"].append(workout_data)

    with open(DATA_FILE, "w") as file:
        json.dump(data, file, indent=4)


def load_data():

    exercises = []
    workouts = []

    try:
        with open(DATA_FILE, "r") as file:
            data = json.load(file)

    except FileNotFoundError:
        return exercises, workouts

    for item in data["exercises"]:

        exercise = Exercise(
            item["name"],
            item["muscle_group"],
            item["equipment"]
        )

        exercises.append(exercise)

    for item in data["workouts"]:

        workout = Workout(item["date"])

        for entry in item["logs"]:

            exercise = exercises[entry["exercise_index"]]

            log = ExerciseLog(
                exercise,
                entry["sets"],
                entry["reps"],
                entry["weight"]
            )

            workout.add_log(log)

        workouts.append(workout)

    return exercises, workouts
