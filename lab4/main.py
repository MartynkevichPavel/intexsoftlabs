TRANSITIONS = {
    "new": {"qualified", "lost"},
    "qualified": {"proposal", "lost"},
    "proposal": {"won", "lost"},
    "won": set(),
    "lost": set(),
}


def can_transit(current: str, new: str) -> bool:
    if current not in TRANSITIONS:
        raise ValueError(f"unknown status: {current}")
    if new not in TRANSITIONS:
        raise ValueError(f"unknown status: {new}")
    return new in TRANSITIONS[current]


def transit(current: str, new: str) -> str:
    if not can_transit(current, new):
        raise ValueError(f"cannot transit {current} -> {new}")
    return new