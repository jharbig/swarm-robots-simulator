# Short overview of the simulator

## How to get stated
* download the repository
* install python 3.10 (or higher), numpy and PyQt5
* execute one of the files in `demo/example_executions`
* click "Run" in the UI
* you should see the simulation of one of our algorithms as follows

![img.png](img.png)


## User Guide
* A user guide can be found in `User Guide/swarm_simulator.pdf`

## How to participate
* check out `main` branch
* create a folder with your own name
* do only push changes in this folder
  * exception: folder `test` (see 'How to test' below) and file `demo/manual_execution.py` (see 'How to execute algorithm' below)
* if changes in other folders are needed, contact jharbig@mail.upb.de or the owner of the folder
* please use branch `development`, there is no need for different branches when everybody is working in its own folder

## Folder structure
* `demo` contains some basic documentation and example execution
* `simulator` contains the logic of the simulation and visualisation as well as base classes to inherit from
* `test` contains all tests
* `utility` contains some useful functions, e.g. for computation of coordinates

## How to execute an algorithm
* you can execute the files in `demo/example_executions`, the simulator and visualisation should work out of the box when python 3.7 or higher is installed
* if you like to execute a different algorithm or configuration follow the instruction in `demo/manual_execution_template.py`
   * you need to create your own file for that
   * or can use the file `demo/manual_execution.py` for changes which are not commited (it is listed in .gitignore)
* when executing the files, a window should open
   * on the left is a plot with points, which represent the robots
   * on the right are buttons to interact with the simulation
   * a continous animation of the algorithm can be started with `run` and stoped with `stop` (backwards with `run backwards`)
   * you can also animate single steps with `step forward` and `step backwards` when the continuous animation ist stoped
   * you can jump to a specific timestep. Enter the required timestep (integer) in the text field and press `jump to timestep`

## How to create your own algorithm
* the file `demo/class_overview.py` gives a documentation how to create your own algorithm
* please do this in your own folder
  * add test which check the executability of your algorithm
  * see 'How to test' below
  * this helps to identify problems caused by changes in other parts of the simulator early
* when your algorithm is in a final state, we can move it to the folder `algorithm` and add an example execution in `demo/example_execution`
  * please contact jharbig@mail.upb.de before doing this
  * the algorithm should consists of one file, but it can import files from your own folder
  * the example execution should only consists of one file created with the instruction in `demo/manual_execution_template.py`
  * please document your code carefully

## How to test
* please add test in the folder `test`
* the test enviroment is pytest (https://docs.pytest.org/en/7.2.x/)
* to start an automated test, open a terminal in this folder and execute `$ pytest`
  * most IDEs can do this for you. e.g. in PyCharm w right-click on folder `test` select `run pytest in test)`
  * The desired output should be:
```
============================= test session starts ==============================
collecting ... collected 60 items

abort_condition_test.py::test_abort_when_swarm_in_square_of_size_tau PASSED [  1%]
algorithm_general_test.py::test_triangle_plot_robot PASSED               [  3%]
algorithm_general_test.py::test_approx_triangle_plot_robot PASSED        [  5%]
                    .
                    .
                    .
visualizer_test.py::test_plot_colors_and_additional_datas PASSED         [ 98%]
visualizer_test.py::test_debug_plot PASSED                               [100%]

======================== 60 passed, 6 warnings in 5.74s ========================
```
* create your own test files in pytest format
  * roughly each of your python files should get its own test file
  * roughly each function should get its own test method
  * to test a robot class on its compatibility with the simulator please add the following to your tests (also pay attention to the warnings):
```
from test.algorithm_general_test import execute_algorithm_with_asserts

def test_your_cool_robot():
    execute_algorithm_with_asserts(YourCoolRobot)
```
* make sure, your test do not fail before commiting files

## Overview on important classes

In the following we are going to explain the most important classes of our project to come up with own robot algorithms.
Notice that so far 2D was in focus of this project. More dimensions are generally supported but are not optimized regarding runtime.


### Robotmodel
First you will have to create a robotmodel to define the environment your robot lives in.
You can do this as follows:

```python
from simulator.robotmodel import Robotmodel
rm = Robotmodel()
```
To match it to your expected environment you can overwrite the following optional parameters in the constructor call: ``` viewing_range, dimensions, viewing_range_type, 
time_model, grid, luminous, initial_light, limit_circle_size```.

### Robot
To write your own robot you have to inherit from our ```DefaultRobot``` class. Your task is to overwrite its ```look_compute``` method and return the target position as tuple (e.g. ```(3,4)```). To compute the target position you can make use of the ```self.compute_neighborhood``` method. This method returns all robots in viewing range of this entity as a list of robot objects. You can just directly access their attributes as for example with ```some_robot.position```. Notice that the neighborhood method also returns the robot we call it from itself. A code snippet for a very simple robot implementation could look as follows:

```python
from simulator.robot import Robot


class CuteRobot(Robot):
    def look_compute():
        my_funny_neighborhood = self.compute_neighborhood()  # list of CuteRobots in the neighborhood of this entity.
        return self.position
```


### Swarm
To construct a swarm out of your robots you can create a swarm object as follows: 

```python
from simulator.swarm import Swarm

coordinates = [(1,3),(2,4),(1,2)] # A list of tuples 
s = Swarm(robot_coordinates = coordinates, 
            Robot = CuteRobot, 
            robot_model = rm) # CuteRobot and rm are defined as above
```

The swarm holds all our robots in a list and is the operational unit to exectue the Look-Compute-Move cycles (LCM cycles). At point of documentation only *FSYNC* was supported so far. If you want to run an own implementation of visualization you have to access the ```run``` and/or ```run_step()``` method of our swarm.


### Visualization
To actually see your robots move you can create a ```Visualizer``` object as follows:

```python
from simulator.visualizer import Visualizer

v = Visualizer(swarm=s,
            time_offset=0,  # Time offset to extend the time between two "frames"
            xlimit=(0,100), # manually overwrite x-axis max and min value
            ylimit=(0,100)) # manually overwrite y-axis max and min value
```

This visualization implementation is based on ```matplotlib```. If you want an own implementation you can just inherit from our default visualizer and overwrite the outputting methods. To run the visualization you can execute ```v.run()``` or ```v.run_step()``` if you need single (*FSYNC*) steps.


### Utility Functions

To make thinks easier you can find methods to generate swarm coordinates in our utility package. For example you can generate a rectangle formed swarm as follows:

```python
from simulator.utility import *

coordinates = SwarmCoordinates.rectangle_swarm_empty_middle(20,30)
```

The coordinates are according to the pattern described above (i.e. a list of tuples).

## User Guide
* A user guide can be found in folder `User Guide`
