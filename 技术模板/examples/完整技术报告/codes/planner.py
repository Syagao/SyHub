def cruise_time(distance, max_speed, acceleration):
    # 短行程和临界行程都没有匀速段
    threshold = max_speed**2 / acceleration
    if distance <= threshold:
        return 0.0
    return (distance - threshold) / max_speed
