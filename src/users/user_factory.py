from .fast_api_user import FastAPIUser


def get_user_class(user_type: str = "default"):
    """
    Return the Locust user class associated with the requested identifier.

    Parameters
    ----------
    user_type : str, optional
        Logical identifier of the user behaviour to load. Defaults to
        ``"default"``.

    Returns
    -------
    type[HttpUser]
        The class that implements the requested behaviour. At the moment this
        always resolves to :class:`FastAPIUser`.
    """
    normalized = (user_type or "default").lower()
    if normalized in {"default", "fast_api"}:
        return FastAPIUser
    return FastAPIUser
