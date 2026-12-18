import pytest
from src.models import Exercise, ExerciseLog, Workout


def test_create_exercise():
    exercise = Exercise("Bench Press", "Chest", "Barbell")

    assert exercise.name == "Bench Press"
    assert exercise.muscle_group == "Chest"
    assert exercise.equipment == "Barbell"


def test_create_exercise_log():
    exercise = Exercise("Bench Press", "Chest", "Barbell")
    log = ExerciseLog(exercise, 3, 10, 40)

    assert log.exercise == exercise
    assert log.sets == 3
    assert log.reps == 10
    assert log.weight == 40


def test_create_workout():
    workout = Workout("17-12-2026")

    assert workout.date == "17-12-2026"
    assert workout.logs == []


def test_add_log():
    exercise = Exercise("Bench Press", "Chest", "Barbell")
    log = ExerciseLog(exercise, 3, 10, 40)

    workout = Workout("17-12-2026")
    workout.add_log(log)

    assert len(workout.logs) == 1
    assert workout.logs[0] == log


def test_invalid_sets():
    exercise = Exercise("Bench Press", "Chest", "Barbell")

    with pytest.raises(ValueError):
        ExerciseLog(exercise, -3, 10, 40)


def test_invalid_weight():
    exercise = Exercise("Bench Press", "Chest", "Barbell")

    with pytest.raises(ValueError):
        ExerciseLog(exercise, 3, 10, -40)