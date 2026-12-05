"""Backend implementations of FCFS, SSTF, and SCAN (Elevator) disk scheduling."""

def validate_input(head, requests, low, high, direction):
    if low < 0 or high <= low:
        raise ValueError("Disk minimum must be non-negative and maximum must be greater than minimum.")
    if not low <= head <= high:
        raise ValueError("Initial head position must be within the disk cylinder range.")
    if not requests:
        raise ValueError("Enter at least one cylinder request.")
    if any(not low <= cylinder <= high for cylinder in requests):
        raise ValueError(f"Every request must be between {low} and {high}.")
    if direction not in ("left", "right"):
        raise ValueError("Choose left or right as the initial SCAN direction.")

def _result(name, start, path, service_sequence):
    current = start
    movements = []
    total = 0
    for cylinder in path:
        distance = abs(cylinder - current)
        movements.append({"from": current, "to": cylinder, "distance": distance})
        total += distance
        current = cylinder
    return {"name": name, "service_sequence": service_sequence,
            "movement_steps": movements, "total_movement": total}

def fcfs(head, requests):
    return _result("FCFS", head, list(requests), list(requests))

def sstf(head, requests):
    pending = list(requests)
    order = []
    current = head
    while pending:
        # Cylinder number is the deterministic tie-breaker for equal distances.
        chosen = min(pending, key=lambda cylinder: (abs(cylinder - current), cylinder))
        pending.remove(chosen)
        order.append(chosen)
        current = chosen
    return _result("SSTF", head, order, order)

def scan(head, requests, low, high, direction):
    left = sorted((c for c in requests if c < head), reverse=True)
    right = sorted(c for c in requests if c >= head)
    path = []
    if direction == "right":
        path.extend(right)
        if path and path[-1] != high:
            path.append(high)
        elif not path:
            path.append(high)
        path.extend(sorted(left))
    else:
        path.extend(left)
        if path and path[-1] != low:
            path.append(low)
        elif not path:
            path.append(low)
        path.extend(sorted(right, reverse=True))
    # Remove boundary markers from the service sequence; only actual requests count.
    service = [c for c in path if c in requests]
    return _result("SCAN (Elevator)", head, path, service)

def simulate_all(head, requests, low, high, direction):
    return [fcfs(head, requests), sstf(head, requests),
            scan(head, requests, low, high, direction)]
