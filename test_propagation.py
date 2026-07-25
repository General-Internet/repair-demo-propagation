from producer import FIELDS
from consumer import serialize

def test_propagation():
    assert set(serialize().keys()) == set(FIELDS)
