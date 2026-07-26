from marshmallow import Schema, fields, validate


class ExerciseSchema(Schema):
    id = fields.Int(dump_only=True)
    name = fields.Str(required=True, validate=validate.Length(min=1, max=100))
    category = fields.Str(
        required=True,
        validate=validate.OneOf(["cardio", "strength", "flexibility", "balance"]),
    )
    equipment_needed = fields.Bool(load_default=False)


class WorkoutExerciseSchema(Schema):
    id = fields.Int(dump_only=True)
    workout_id = fields.Int(dump_only=True)
    exercise_id = fields.Int(required=True)
    sets = fields.Int(validate=validate.Range(min=1, max=100), allow_none=True)
    reps = fields.Int(validate=validate.Range(min=1, max=1000), allow_none=True)
    duration_seconds = fields.Int(
        validate=validate.Range(min=1, max=36000), allow_none=True
    )
    exercise = fields.Nested(ExerciseSchema, dump_only=True)


class WorkoutSchema(Schema):
    id = fields.Int(dump_only=True)
    name = fields.Str(required=True, validate=validate.Length(min=1, max=100))
    date = fields.Date(load_default=None)
    notes = fields.Str(required=False, allow_none=True, validate=validate.Length(max=255))
    workout_exercises = fields.Nested(WorkoutExerciseSchema, many=True, dump_only=True)


exercise_schema = ExerciseSchema()
exercises_schema = ExerciseSchema(many=True)
workout_schema = WorkoutSchema()
workouts_schema = WorkoutSchema(many=True)
workout_exercise_schema = WorkoutExerciseSchema()