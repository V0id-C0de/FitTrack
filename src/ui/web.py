def run():
    import streamlit as st
    from datetime import date
    from src.models import Exercise, ExerciseLog, Workout
    from src.services.storage import save_data, load_data

    st.set_page_config(page_title='FitTrack', page_icon='💪', layout='wide')
    st.title('💪 FitTrack')
    st.caption('Your personal gym workout tracker')

    # Reload the saved objects on each Streamlit rerun.
    try:
        exercises, workouts = load_data()
    except (ValueError, KeyError, IndexError, TypeError, OSError) as error:
        st.error(f'Could not load workout data: {error}')
        st.stop()

    if 'active_workout' not in st.session_state:
        st.session_state.active_workout = None

    page = st.sidebar.radio('Navigation', ['Dashboard', 'Add exercise', 'Exercise library', 'Create workout', 'Record exercise', 'Workout history', 'Statistics'])

    def persist():
        try:
            save_data(exercises, workouts)
            return True
        except (OSError, ValueError, TypeError) as error:
            st.error(f'Could not save data: {error}')
            return False

    def workout_label(index):
        return f'Workout {index + 1} — {workouts[index].date}'

    def log_rows(workout):
        return [{'Exercise': log.exercise.name, 'Sets': log.sets, 'Reps': log.reps, 'Weight (kg)': log.weight} for log in workout.logs]

    def metrics():
        a, b, c = st.columns(3)
        a.metric('Exercises', len(exercises))
        b.metric('Workouts', len(workouts))
        c.metric('Exercise records', sum(len(w.logs) for w in workouts))

    if page == 'Dashboard':
        metrics()
        st.subheader('Latest workout')
        if workouts:
            st.write(workouts[-1].date)
            if workouts[-1].logs:
                st.dataframe(log_rows(workouts[-1]), use_container_width=True, hide_index=True)
            else:
                st.info('No exercises recorded in this workout yet.')
        else:
            st.info('Add an exercise and create your first workout using the sidebar.')

    elif page == 'Add exercise':
        st.header('Add exercise')
        with st.form('add_exercise', clear_on_submit=True):
            name = st.text_input('Exercise name')
            muscle = st.text_input('Muscle group')
            equipment = st.text_input('Equipment')
            if st.form_submit_button('Add exercise'):
                if not name.strip():
                    st.error('Exercise name cannot be empty.')
                else:
                    exercises.append(Exercise(name.strip(), muscle.strip(), equipment.strip()))
                    if persist():
                        st.success('Exercise added successfully.')

    elif page == 'Exercise library':
        st.header('Exercise library')
        if exercises:
            search = st.text_input('Search exercises')
            rows = [{'Exercise': e.name, 'Muscle group': e.muscle_group, 'Equipment': e.equipment} for e in exercises if search.lower() in f'{e.name} {e.muscle_group} {e.equipment}'.lower()]
            if rows:
                st.dataframe(rows, use_container_width=True, hide_index=True)
            else:
                st.info('No matching exercises.')
        else:
            st.info('No exercises available.')

    elif page == 'Create workout':
        st.header('Create workout')
        with st.form('create_workout'):
            workout_date = st.date_input('Workout date', value=date.today())
            if st.form_submit_button('Create workout'):
                workouts.append(Workout(workout_date.strftime('%d-%m-%Y')))
                if persist():
                    st.session_state.active_workout = len(workouts) - 1
                    st.success('Workout created. Open Record exercise to add logs.')

    elif page == 'Record exercise':
        st.header('Record exercise')
        if not workouts:
            st.info('Create a workout first.')
        elif not exercises:
            st.info('Add an exercise first.')
        else:
            active = st.session_state.active_workout
            default = active if isinstance(active, int) and 0 <= active < len(workouts) else len(workouts) - 1
            selected = st.selectbox('Workout', range(len(workouts)), index=default, format_func=workout_label)
            st.session_state.active_workout = selected
            with st.form('record_exercise'):
                exercise_index = st.selectbox('Exercise', range(len(exercises)), format_func=lambda i: f'{exercises[i].name} — {exercises[i].equipment} (#{i+1})')
                sets = st.number_input('Sets', min_value=1, value=3, step=1)
                reps = st.number_input('Repetitions', min_value=1, value=10, step=1)
                weight = st.number_input('Weight (kg)', min_value=0.0, value=0.0, step=0.5)
                if st.form_submit_button('Record exercise'):
                    try:
                        log = ExerciseLog(exercises[exercise_index], sets, reps, weight)
                        workouts[selected].add_log(log)
                        if persist():
                            st.success('Exercise recorded successfully.')
                    except ValueError as error:
                        st.error(str(error))
            if workouts[selected].logs:
                st.subheader('Current workout records')
                st.dataframe(log_rows(workouts[selected]), use_container_width=True, hide_index=True)

    elif page == 'Workout history':
        st.header('Workout history')
        if not workouts:
            st.info('No workouts recorded.')
        for i in reversed(range(len(workouts))):
            workout = workouts[i]
            with st.expander(workout_label(i), expanded=(i == len(workouts)-1)):
                if workout.logs:
                    st.dataframe(log_rows(workout), use_container_width=True, hide_index=True)
                else:
                    st.info('No exercise records.')

    elif page == 'Statistics':
        st.header('Statistics')
        metrics()
        if workouts:
            st.subheader('Exercise records per workout')
            st.bar_chart({'Workout': [workout_label(i) for i in range(len(workouts))], 'Records': [len(w.logs) for w in workouts]}, x='Workout', y='Records')
        if exercises:
            st.subheader('Maximum recorded weight by exercise')
            index = st.selectbox('Select exercise', range(len(exercises)), format_func=lambda i: f'{exercises[i].name} (#{i+1})')
            labels, weights = [], []
            for i, workout in enumerate(workouts):
                values = [log.weight for log in workout.logs if log.exercise is exercises[index]]
                if values:
                    labels.append(workout_label(i))
                    weights.append(max(values))
            if weights:
                st.bar_chart({'Workout': labels, 'Weight (kg)': weights}, x='Workout', y='Weight (kg)')
            else:
                st.info('No records for this exercise yet.')

    st.sidebar.caption('Data is stored locally in data.json. Use one interface at a time.')
