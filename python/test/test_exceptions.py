import fastrpc


def test_repr():
    """repr of the exceptions has the documented form."""
    assert repr(fastrpc.Error('message')) == '<fastrpc.Error>'
    assert repr(fastrpc.ResponseError('message')) \
        == '<fastrpc.ResponseError: message>'
    assert repr(fastrpc.ProtocolError(100, 'message')) \
        == '<fastrpc.ProtocolError: 100, message>'
    assert repr(fastrpc.Fault(100, 'message')) \
        == '<fastrpc.Fault: 100, message>'

    # NOTE: We cannot test constructor with method since the MethodObject
    # has no Python wrapper.
    #assert repr(fastrpc.ResponseError('message', method)) == ''
    #assert repr(fastrpc.ProtocolError(100, 'message', method)) == ''
    #assert repr(fastrpc.Fault(100, 'message', method)) == ''


def test_str():
    """str of the exceptions has the documented form."""
    assert str(fastrpc.Error('message')) == '<fastrpc.Error>'
    assert str(fastrpc.ResponseError('message')) \
        == '<fastrpc.ResponseError: message>'
    assert str(fastrpc.ProtocolError(100, 'message')) \
        == '<fastrpc.ProtocolError: 100, message>'
    assert str(fastrpc.Fault(100, 'message')) \
        == '<fastrpc.Fault: 100, message>'

    # NOTE: We cannot test constructor with method since the MethodObject
    # has no Python wrapper.
    #assert str(fastrpc.ResponseError('message', method)) == ''
    #assert str(fastrpc.ProtocolError(100, 'message', method)) == ''
    #assert str(fastrpc.Fault(100, 'message', method)) == ''
