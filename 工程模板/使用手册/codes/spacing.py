def spacing_mm(speed_mps, period_ms):
    if period_ms <= 0:
        raise ValueError("period must be positive")
    return abs(speed_mps) * period_ms
