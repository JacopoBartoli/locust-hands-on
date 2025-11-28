from .ramp_up_shape import RampUpShape
from .plateau_shape import PlateauShape
from .spike_shape import SpikeShape


def get_shape_instance(shape_type: str = "rampup", overrides=None):
    """
    Return the load-test shape that matches the provided identifier.

    Parameters
    ----------
    shape_type : str, optional
        Logical identifier of the shape to instantiate. Accepted values are
        ``"rampup"``, ``"plateau"`` and ``"spike"``. Defaults to ``"rampup"``.

    Returns
    -------
    BaseShape
        Instance of :class:`RampUpShape`, :class:`PlateauShape` or
        :class:`SpikeShape`.
    """
    shape = shape_type.lower()
    stages = None
    if overrides:
        shape_cfg = overrides.get(shape) or {}
        stages = shape_cfg.get("stages") or shape_cfg.get("stages_override") or shape_cfg

    if shape == "spike":
        return SpikeShape(stages=stages)
    elif shape == "plateau":
        return PlateauShape(stages=stages)
    elif shape == "rampup":
        return RampUpShape(stages=stages)
    else:
        return None

