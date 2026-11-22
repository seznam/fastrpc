import pytest
from fastrpc import Boolean


def test_comparable():
    """Boolean compares with Boolean using all comparison operators."""
    assert Boolean(True) == Boolean(True)
    assert Boolean(False) == Boolean(False)
    assert Boolean(True) != Boolean(False)
    assert Boolean(False) != Boolean(True)

    assert Boolean(True) >= Boolean(True)
    assert Boolean(True) >= Boolean(False)
    assert Boolean(False) < Boolean(True)
    assert Boolean(True) > Boolean(False)
    assert Boolean(False) <= Boolean(True)
    assert Boolean(True) <= Boolean(True)
    assert Boolean(False) <= Boolean(False)


def test_other_comparable():
    """Boolean compares with other types and works in conditions."""
    assert Boolean(True) == True
    assert Boolean(False) == False
    assert Boolean(True) != False
    assert Boolean(False) != True

    assert True == Boolean(True)
    assert False == Boolean(False)
    assert True != Boolean(False)
    assert False != Boolean(True)

    assert Boolean(True) != None
    assert Boolean(True) != ""

    # truthiness in conditions
    cond_pass = False
    if Boolean(True):
        cond_pass = True
    assert cond_pass

    cond_pass = True
    if Boolean(False):
        cond_pass = False
    assert cond_pass

    # gt, lt ... etc throw
    with pytest.raises(TypeError):
        Boolean(False) > "asdfas"
