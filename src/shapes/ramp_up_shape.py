class RampUpShape:
    """
    Load shape that gradually increases the amount of simulated users.

    Attributes
    ----------
    stages : list[dict[str, int]]
        Sequence of stage definitions containing ``duration``, ``users`` and
        ``spawn_rate`` keys.
    """
    def __init__(self, stages=None):
        default_stages = [
            {"duration": 60, "users": 5, "spawn_rate": 1},
            {"duration": 120, "users": 10, "spawn_rate": 2},
            {"duration": 180, "users": 20, "spawn_rate": 3},
        ]
        source = stages if stages else default_stages
        self.stages = [dict(stage) for stage in source]
    
    def tick(self, run_time: float):
        """
        Compute the number of users and spawn rate for the current runtime.

        Parameters
        ----------
        run_time : float
            Seconds elapsed since the start of the test.

        Returns
        -------
        tuple[int, int] | None
            Current ``(user_count, spawn_rate)`` pair, or ``None`` when the
            shape is complete.
        """
        for stage in self.stages:
            if run_time < stage["duration"]:
                return (stage["users"], stage["spawn_rate"])
            run_time -= stage["duration"]
        return None

