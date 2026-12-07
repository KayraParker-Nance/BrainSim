from brain import Brain
from main import add_brain_coupling
from main import add_brain
from main import find_brain

def test_add_brain_coupling():
    assert add_brain_coupling("test brain", 0.5) == Brain("test brain", 0.5)

def test_add_brain():
    assert add_brain("test brain") == Brain("test brain")

def test_find_brain():
    brains = [Brain("b1", 0.1), Brain("b2", 0.3), Brain("b3", 0.7)]
    assert find_brain("b2", brains) == Brain("b2", 0.3)


