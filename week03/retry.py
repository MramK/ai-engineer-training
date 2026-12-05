
def calculate_backoff(
        attempt: int,
        base_delay: float=1.0,
        multiplier: float=2.0,
) -> float:

    if attempt <0 :
        raise ValueError("attempt must be non negative")

    if base_delay <0:
        raise ValueError("base_delay must be non negative")

    return float(base_delay *(multiplier** attempt))