pyinstaller --onefile --windowed
--icon=assets/quiz.ico --add-data="quiz.kv:." --hidden-import=quiz_dict --name="Quiz-Game" main.py