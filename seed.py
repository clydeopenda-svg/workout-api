from datetime import date

from app import app, db
from models import Workout, Exercise, WorkoutExercise

with app.app_context():
    print("Clearing existing data...")
    WorkoutExercise.query.delete()
    Exercise.query.delete()
    Workout.query.delete()
    db.session.commit()

    print("Seeding exercises...")
    push_up = Exercise(name="Push Up", category="strength", equipment_needed=False)
    squat = Exercise(name="Squat", category="strength", equipment_needed=False)
    running = Exercise(name="Running", category="cardio", equipment_needed=False)
    plank = Exercise(name="Plank", category="strength", equipment_needed=False)
    yoga_stretch = Exercise(name="Yoga Stretch", category="flexibility", equipment_needed=False)
    deadlift = Exercise(name="Deadlift", category="strength", equipment_needed=True)

    db.session.add_all([push_up, squat, running, plank, yoga_stretch, deadlift])
    db.session.commit()

    print("Seeding workouts...")
    morning_workout = Workout(name="Morning Strength", date=date(2026, 7, 20), notes="Full body strength session")
    cardio_day = Workout(name="Cardio Blast", date=date(2026, 7, 22), notes="High intensity cardio")
    recovery_day = Workout(name="Recovery Flow", date=date(2026, 7, 24), notes="Light stretching")

    db.session.add_all([morning_workout, cardio_day, recovery_day])
    db.session.commit()

    print("Linking exercises to workouts...")
    db.session.add_all([
        WorkoutExercise(workout_id=morning_workout.id, exercise_id=push_up.id, sets=3, reps=15),
        WorkoutExercise(workout_id=morning_workout.id, exercise_id=squat.id, sets=4, reps=12),
        WorkoutExercise(workout_id=morning_workout.id, exercise_id=plank.id, duration_seconds=60),
        WorkoutExercise(workout_id=cardio_day.id, exercise_id=running.id, duration_seconds=1800),
        WorkoutExercise(workout_id=cardio_day.id, exercise_id=deadlift.id, sets=5, reps=5),
        WorkoutExercise(workout_id=recovery_day.id, exercise_id=yoga_stretch.id, duration_seconds=600),
    ])
    db.session.commit()

    print("Done seeding!")