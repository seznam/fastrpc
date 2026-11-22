""" Testcases for datime types DateTime, LocalTime, UTCTime
"""

import pytest
from fastrpc import DateTime, LocalTime, UTCTime

DATETYPES = [DateTime, LocalTime, UTCTime]
NON_DATETIME_TYPES = [LocalTime, UTCTime]


def factory(datetype):
    """Creates an instance of the given type the way the tests expect."""
    if datetype is DateTime:
        return datetype("2015-07-22T13:53:01+0000")
    return datetype()


@pytest.fixture(params=DATETYPES)
def datetype(request):
    """Every datetime type of frpc."""
    return request.param


@pytest.fixture(params=NON_DATETIME_TYPES)
def simple_datetype(request):
    """Datetime types without own init and compare tests."""
    return request.param


def test_convert_unicode(datetype):
    """DateTime round trips through its value."""
    assert DateTime(DateTime("2016-01-02").value) == DateTime("2016-01-02")


def test_compare(simple_datetype):
    """Test <, >, ==."""
    datetype = simple_datetype
    assert datetype(1408967234) == datetype(1408967234)
    assert datetype(1408967234) > datetype(1408967233)
    assert datetype(1408967233) < datetype(1408967234)
    assert datetype(1) < datetype(1408967234)


def test_datetime_compare():
    """DateTime compares by the time zone offset too."""
    date_a = DateTime(123, 2)
    date_b = DateTime(123, 1)

    assert date_a < date_b


def test_othertype_comparable(datetype):
    """Test ==, != against other types."""
    d0 = DateTime("19700101T01:00:00+0000")
    d1 = DateTime("19710101T01:00:00+0000")

    assert not d0 == "19700101T01:00:00+0000"
    assert d0 != "19700101T01:00:00+0000"

    for other in (True, False, "", "True"):
        assert d0 != other
        assert d1 != other
        assert not d0 == other
        assert not d1 == other

    # gt, lt ... etc throw
    with pytest.raises(Exception):
        d1 < ""

    with pytest.raises(Exception):
        d1 > ""


def test_init(simple_datetype):
    """The types can be created with and without arguments."""
    factory(simple_datetype)
    simple_datetype(123)
    simple_datetype()


def test_datetime_init():
    """DateTime can be created from a string and from two numbers."""
    factory(DateTime)
    DateTime(123, 3)


def test_str(datetype):
    """The types can be converted to str."""
    str(factory(datetype))


def test_getattr(datetype):
    """The types have the documented attributes."""
    date = factory(datetype)
    for name in ('year', 'month', 'min', 'sec', 'value', 'timeZone'):
        assert hasattr(date, name)


def test_setattr(datetype):
    """The attributes of the types can be assigned."""
    date = factory(datetype)
    setattr(date, "year", 1)
    assert date.year == 1
    date.year = 3
    assert date.year == 3
