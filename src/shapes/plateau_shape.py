class PlateauShape:
    """
    Load shape that holds the number of concurrent users near a plateau.

    Attributes
    ----------
    stages : list[dict[str, int]]
        Stage configuration with ``duration``, ``users`` and ``spawn_rate``.
    """
    def __init__(self, stages=None):
        default_stages = [
            {"duration": 60, "users": 10, "spawn_rate": 2},
            {"duration": 300, "users": 30, "spawn_rate": 5},
            {"duration": 360, "users": 0,  "spawn_rate": 2},
        ]
        source = stages if stages else default_stages
        self.stages = [dict(stage) for stage in source]
    
    def tick(self, run_time: float):
        """
        Compute the users/spawn rate tuple for the provided runtime.

        Parameters
        ----------
        run_time : float
            Seconds elapsed since the beginning of the test.

        Returns
        -------
        tuple[int, int] | None
            ``(user_count, spawn_rate)`` for the current stage, or ``None``
            when the plateau sequence has finished.
        """
        for stage in self.stages:
            if run_time < stage["duration"]:
                return (stage["users"], stage["spawn_rate"])
            run_time -= stage["duration"]
        return None

