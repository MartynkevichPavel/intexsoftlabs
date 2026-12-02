import pytest
from main import can_transit, transit


def test_can_transit_valid():
    assert can_transit("new", "qualified") is True
    assert can_transit("qualified", "proposal") is True
    assert can_transit("proposal", "won") is True


def test_can_transit_invalid():
    assert can_transit("new", "won") is False
    assert can_transit("won", "new") is False


def test_can_transit_terminal_states():
    assert can_transit("won", "lost") is False
    assert can_transit("lost", "qualified") is False


def test_can_transit_unknown_status_raises():
    with pytest.raises(ValueError):
        can_transit("unknown", "new")
    with pytest.raises(ValueError):
        can_transit("new", "unknown")


def test_transit_ok():
    assert transit("new", "qualified") == "qualified"


def test_transit_forbidden_raises():
    with pytest.raises(ValueError):
        transit("new", "won")


def test_transit_terminal_raises():
    with pytest.raises(ValueError):
        transit("won", "lost")