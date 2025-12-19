 pyinstaller --onefile --windowed
--icon=images/icone.ico --add-data="Galaxy.kv:." --add-data="menu.kv:." --add-data="
images:images" --add-data="fonts:fonts" --add-data="audio:audio" --hidden-import=transform --hidden-import=user_actions --hidden-import=menu --name="GalaxaApp" main.py