import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from quwenyu.core import assess


def test_in_band_is_stable():
    r = assess({"cpu": 0.5}, {"cpu": (0.0, 0.8)})
    assert r["stable"] and not r["drift"]


def test_out_of_band_gives_action():
    r = assess({"cpu": 0.95, "mem": None}, {"cpu": (0.0, 0.8), "mem": (0.1, 0.9)})
    assert not r["stable"]
    assert r["actions"]["cpu"] == "lower" and r["actions"]["mem"] == "observe"
