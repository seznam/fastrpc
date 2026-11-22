import pytest
import fastrpc


def test_preread():
    """The preRead callback is called by serve."""
    calls = []

    def preread():
        calls.append(True)

    server = fastrpc.Server(readTimeout=0, callbacks={"preRead": preread})

    try:
        server.serve(0)
    except:
        pass

    assert calls


def test_preread_raised():
    """An exception raised in preRead is turned into fastrpc.Fault."""
    fault_string = "Unhandled exception in preread " \
                   "<class 'ValueError'>: something"

    def preread():
        raise ValueError("something")

    server = fastrpc.Server(readTimeout=0, callbacks={"preRead": preread})

    with pytest.raises(fastrpc.Fault) as info:
        server.serve(0)

    assert info.value.faultString == fault_string
