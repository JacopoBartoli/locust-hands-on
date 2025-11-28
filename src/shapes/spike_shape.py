class SpikeShape:
    """
    Load shape that produces a fast spike of activity.

    Attributes
    ----------
    stages : list[dict[str, int]]
        Stage configuration with ``duration``, ``users`` and ``spawn_rate``.
    """
    def __init__(self, stages=None):
        default_stages = [
            {"duration": 20, "users": 5,   "spawn_rate": 2},
            {"duration": 40, "users": 100, "spawn_rate": 50},
            {"duration": 90, "users": 10,  "spawn_rate": 2},
        ]
        source = stages if stages else default_stages
        self.stages = [dict(stage) for stage in source]
    
    def tick(self, run_time: float):
        """
        Resolve the users/spawn-rate tuple for the spike profile.

        Parameters
        ----------
        run_time : float
            Seconds elapsed since the test started.

        Returns
        -------
        tuple[int, int] | None
            ``(user_count, spawn_rate)`` for the current stage, or ``None`` if
            the spike has completed.
        """
        for stage in self.stages:
            if run_time < stage["duration"]:
                return (stage["users"], stage["spawn_rate"])
            run_time -= stage["duration"]
        return None

