import numpy as np
import types
import inspect


class Robotmodel:
    """
    The class Robotmodel provides all settings which are relevant and important to a simulation of a swarm.
    Most attributes have assigned default values. However, we recommend to overwrite every value for the individual simulation and algorithm to match the setting of the expected simulation.
    """

    _supported_viewing_types = ["circle", "square"]
    _supported_dimensions = [2]
    _supported_time_models = ["fsync"]

    @staticmethod
    def get_default_robot_model():
        return Robotmodel(
            viewing_range=3,
            dimensions=2,
            viewing_range_type="circle",
            time_model="fsync",
            grid=False,
            debug=True,
            luminous=False,
            step_size=0.1,
            dynamic =False,
            initial_light="init",
            limit_circle_size=1,
            join_multiple_robots=False,
            robot_model_is_used_only_for_update=False
        )

    ###################################################################################
    # ------------------- init and property attributes block begins -------------------#
    ###################################################################################
    def __init__(
        self,
        viewing_range=None,
        dimensions=None,
        viewing_range_type=None,
        time_model=None,
        grid=None,
        debug=None,
        luminous=None,
        step_size=None,
        dynamic=None,
        initial_light=None,
        limit_circle_size=None,
        join_multiple_robots=None,
        robot_model_is_used_only_for_update=True,  # This is importand, that no errors are thrown for "None" assignments
        **kwargs
    ):
        self.robot_model_is_used_only_for_update = robot_model_is_used_only_for_update
        self.dimensions = dimensions
        self.viewing_range = viewing_range
        self.viewing_range_type = viewing_range_type
        self.time_model = time_model
        self.grid = grid
        self.debug = debug
        self.luminous = luminous
        self.step_size = step_size
        self.dynamic = dynamic
        self.initial_light = initial_light
        self.limit_circle_size = limit_circle_size

        # adds arbitrary attributes
        for attr in kwargs:
            self.__setattr__(attr, kwargs[attr])

    @property
    def robot_model_is_used_only_for_update(self):
        return self._robot_model_is_used_only_for_update

    @robot_model_is_used_only_for_update.setter
    def robot_model_is_used_only_for_update(self, is_used_for):
        if "_robot_model_is_used_only_for_update" in self.__dir__():
            raise AttributeError("robot_model_is_used_only_for_update can only be set at __init__")
        if type(is_used_for) != bool:
            raise TypeError("robot_model_is_used_only_for_update must be bool")
        self._robot_model_is_used_only_for_update = is_used_for

    @property
    def viewing_range(self):
        return self._viewing_range

    @viewing_range.setter
    def viewing_range(self, viewing_range):
        if self.robot_model_is_used_only_for_update and viewing_range is None:
            # must be overridden later
            self._viewing_range = None
            return
        elif viewing_range is None:
            raise ValueError("viewing_range cannot be None (except robotmodel is used for override)")

        if type(viewing_range) not in [float, int]:
            raise TypeError(
                "Viewing range has to be a floating point or an integer number."
            )
        if viewing_range < 0:
            raise ValueError("Viewing range can only be positive.")
        self._viewing_range = viewing_range

    @property
    def _vr_vector(self):
        # dimension must not be None in this case
        vec = []
        for _ in range(self.dimensions):
            vec.append(self.viewing_range)
        return np.array(vec)

    @property
    def limit_circle_size(self):
        return self._limit_circle_size

    @limit_circle_size.setter
    def limit_circle_size(self, limit_circle_size):
        if self.robot_model_is_used_only_for_update and limit_circle_size is None:
            # must be overridden later
            self._limit_circle_size = None
            return
        elif limit_circle_size is None:
            raise ValueError("limit_circle_size cannot be None (except robotmodel is used for override)")

        if type(limit_circle_size) not in [float, int]:
            #print(limit_circle_size)
            raise TypeError(
                "limit_circle_size has to be a floating point or an integer number."
            )
        if limit_circle_size < 0:
            raise ValueError("limit_circle_size can only be positive.")
        self._limit_circle_size = limit_circle_size

    @property
    def dimensions(self):
        return self._dimensions

    @dimensions.setter
    def dimensions(self, n):
        if self.robot_model_is_used_only_for_update and n is None:
            # must be overridden later
            self._dimensions = None
            return
        elif n is None:
            raise ValueError("dimension cannot be None (except robotmodel is used for override)")

        if type(n) != int:
            raise TypeError("Dimensions can only be of type integer.")
        if n not in self._supported_dimensions:
            raise ValueError(
                "Unsupported dimension! Supported dimensions are "
                + str(self._supported_dimensions)
                + "."
            )
        self._dimensions = n

    @property
    def viewing_range_type(self):
        return self._viewing_range_type

    @viewing_range_type.setter
    def viewing_range_type(self, type):
        if self.robot_model_is_used_only_for_update and type is None:
            # must be overridden later
            self._viewing_range_type = None
            return
        elif type is None:
            raise ValueError("viewing_range_type cannot be None (except robotmodel is used for override)")

        if type not in self._supported_viewing_types:
            raise ValueError(
                "Unsupported type of view! Supported types of view are "
                + str(self._supported_viewing_types)
                + "."
            )
        self._viewing_range_type = type

    @property
    def time_model(self):
        return self._time_model

    @time_model.setter
    def time_model(self, model):
        if self.robot_model_is_used_only_for_update and model is None:
            # must be overridden later
            self._time_model = None
            return
        elif model is None:
            raise ValueError("time_model cannot be None (except robotmodel is used for override)")

        if model not in self._supported_time_models:
            raise ValueError(
                "Unsupported time model! Supported time models are "
                + str(self._supported_time_models)
                + "."
            )
        self._time_model = model

    @property
    def grid(self):
        return self._grid

    @grid.setter
    def grid(self, is_grid):
        if self.robot_model_is_used_only_for_update and is_grid is None:
            # must be overridden later
            self._grid = None
            return
        elif is_grid is None:
            raise ValueError("grid cannot be None (except robotmodel is used for override)")

        if type(is_grid) != bool:
            raise TypeError(
                "Setting can only be in a grid (True) or not in a grid (False)."
            )
        self._grid = is_grid

    @property
    def luminous(self):
        return self._luminous

    @luminous.setter
    def luminous(self, is_lumi):
        if self.robot_model_is_used_only_for_update and is_lumi is None:
            # must be overridden later
            self._luminous = None
            return
        elif is_lumi is None:
            raise ValueError("luminous cannot be None (except robotmodel is used for override)")

        if type(is_lumi) != bool:
            raise TypeError(
                "Setting can only be LUMINOUS (True) or OBLOT (False)."
            )
        self._luminous = is_lumi

    @property
    def initial_light(self):
        return self._initial_light

    @initial_light.setter
    def initial_light(self, initial_light):
        if self.robot_model_is_used_only_for_update and initial_light is None:
            # must be overridden later
            self._initial_light = None
            return
        elif initial_light is None:
            raise ValueError("initial_light cannot be None (except robotmodel is used for override)")

        self._initial_light = initial_light

    @property
    def debug(self):
        return self._debug

    @debug.setter
    def debug(self, d):
        if self.robot_model_is_used_only_for_update and d is None:
            # must be overridden later
            self._debug = None
            return
        elif d is None:
            raise ValueError("debug cannot be None (except robotmodel is used for override)")

        if type(d) != bool:
            raise TypeError("Debug variable has to be of type boolean")
        self._debug = d

    def __copy__(self):
        kwargs = dict()
        for attr in self.get_relevant_attributes():
            kwargs[attr] = self.__getattribute__(attr)
        return Robotmodel(**kwargs)

    def get_relevant_attributes(self):
        res = []
        for attr in self.__dir__():
            if attr[0] == "_":
                continue
            if isinstance(self.__getattribute__(attr), types.MethodType):
                continue
            if isinstance(self.__getattribute__(attr), types.FunctionType):
                continue
            res.append(attr)
        return res

    def __update__(self, robot_model):
        for attr in robot_model.get_relevant_attributes():
            if attr == "robot_model_is_used_only_for_update":
                continue
            if robot_model.__getattribute__(attr) is None:
                continue
            self.__setattr__(attr, robot_model.__getattribute__(attr))




    ###################################################################################
    # ------------------- init and property attributes block ends ---------------------#
    ###################################################################################

