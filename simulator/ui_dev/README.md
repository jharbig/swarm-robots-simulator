# Qt Designer Python

[Qt Designer](https://build-system.fman.io/qt-designer-download) is a graphical tool for building Qt GUIs.

It produces `.ui` files. You can easily convert these files from C++ or Python to display the GUI.

The `swarm_main.py` script (in Swarm_simulator directory) loads and invokes `dialog.ui` from Python. The steps with which it does this are quite easy.

### Create an UI file (.ui)

1. Run Qt Designer and create an `.ui` file
2. After editing ui, convert the `.ui` file to `.py` file by the command `pyuic5 FILENAME.ui -o Swarm_simulator/FILENAME.py` inside that 
   directory.

### Create a static resource file (.qrc)

1. Run Qt Designer and create a `.qrc` file
2. After editing the resources, convert the `.qrc` file to `.py` file by the command 
   `pyrcc5 -o --import-from qrc FILENAME_rc.py FILENAME.qrc` inside that directory. 

### Run the simulator
- `python Swarm_simulator/swarm_main.py run` executes the app and you can debug it on console
