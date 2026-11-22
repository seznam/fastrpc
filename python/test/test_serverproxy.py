import configparser
from types import SimpleNamespace

import pytest
import fastrpc
from fastrpc import ProtocolError

ATTRIBUTES_NAMES = ["host", "port", "url", "last_call", "path"]


@pytest.fixture
def expected():
    """Expected attributes of the ServerProxy created from the url."""
    host = "localhost"
    port = 2424
    path = "/RPC2"
    return SimpleNamespace(
        host=host, port=port, path=path, last_call="",
        url="http://%s:%i%s" % (host, port, path))


def test_getattr(expected):
    """ServerProxy exposes its attributes."""
    client = fastrpc.ServerProxy(
        expected.url, readTimeout=1000, writeTimeout=1000,
        connectTimeout=1000, useBinary=fastrpc.ON_SUPPORT_ON_KEEP_ALIVE,
        hideAttributes=False)

    for attr in ATTRIBUTES_NAMES:
        assert getattr(client, attr) == getattr(expected, attr)


def test_hide_attributes(expected):
    """
    If hideAttributes parametr is set to True in constructor of ServerProxy
    all serverproxy attrs should be taken as frpc call attempt
    (proxy.url(), proxy.path()...)
    """
    default_hide = fastrpc.ServerProxy(
        expected.url, readTimeout=1, writeTimeout=1, connectTimeout=1,
        useBinary=fastrpc.ON_SUPPORT_ON_KEEP_ALIVE)

    without_hide_false = fastrpc.ServerProxy(
        expected.url, readTimeout=1, writeTimeout=1, connectTimeout=1,
        useBinary=fastrpc.ON_SUPPORT_ON_KEEP_ALIVE, hideAttributes=False)

    with_hide = fastrpc.ServerProxy(
        expected.url, readTimeout=1, writeTimeout=1, connectTimeout=1,
        useBinary=fastrpc.ON_SUPPORT_ON_KEEP_ALIVE, hideAttributes=True)

    def try_attr(client):
        for attr in ATTRIBUTES_NAMES:
            assert getattr(client, attr) == getattr(expected, attr)

    def try_typeerror(client, exception):
        for attr in ATTRIBUTES_NAMES:
            with pytest.raises(exception):
                getattr(client, attr)()

    try_attr(without_hide_false)

    try_typeerror(default_hide, ProtocolError)
    try_typeerror(without_hide_false, TypeError)
    try_typeerror(with_hide, ProtocolError)


def test_action(expected):
    """Calling get_<attribute> returns the attribute."""
    client = fastrpc.ServerProxy(
        expected.url, readTimeout=1, writeTimeout=1, connectTimeout=1,
        useBinary=fastrpc.ON_SUPPORT_ON_KEEP_ALIVE)

    for attr in ATTRIBUTES_NAMES:
        assert client("get_" + attr) == getattr(expected, attr)


def test_hooks(expected):
    """The preCall and postCall hooks are called with the method name."""
    method_name = "get_something"
    precall = []
    postcall = []

    def fun_precall(method, args):
        precall.append(method)

    def fun_postcall(method, args, data, err, err_arg):
        postcall.append(method)

    client = fastrpc.ServerProxy(
        expected.url, readTimeout=1000, writeTimeout=1000,
        connectTimeout=1000, useBinary=fastrpc.ON_SUPPORT_ON_KEEP_ALIVE,
        preCall=fun_precall, postCall=fun_postcall)

    try:
        getattr(client, method_name)()
    except:
        pass

    assert precall and all(m == method_name for m in precall)
    assert postcall and all(m == method_name for m in postcall)


def test_raise(expected):
    """A call to an unreachable server raises fastrpc.ProtocolError."""
    client = fastrpc.ServerProxy(
        expected.url, readTimeout=1000, writeTimeout=1000,
        connectTimeout=1000, useBinary=fastrpc.ON_SUPPORT_ON_KEEP_ALIVE)

    with pytest.raises(fastrpc.ProtocolError):
        client.system.listMethods()


def test_configparser(expected):
    """ServerProxy can be created from a config parser section."""
    section = "eggplant"
    config_parser = configparser.ConfigParser()
    config_parser.add_section(section)
    config_parser.set(section, "serverUrl", expected.url)

    client = fastrpc.ServerProxy(config_parser, section)

    assert client("get_host") == expected.host
    assert client("get_port") == expected.port
    assert client("get_url") == expected.url


def test_dict_access(expected):
    """The attributes are available in __dict__ regardless of hiding."""
    clients = [
        fastrpc.ServerProxy(expected.url, hideAttributes=False),
        fastrpc.ServerProxy(expected.url, hideAttributes=True),
    ]

    for client in clients:
        assert client.__dict__['host'] == expected.host
        assert client.__dict__['path'] == expected.path
        assert client.__dict__['port'] == expected.port
        assert client.__dict__['url'] == expected.url
        assert isinstance(client.__dict__['last_call'], str)


def test_reprstr(expected):
    """An attribute access gives a Method object."""
    client = fastrpc.ServerProxy(expected.url)
    assert str(type(client.foo)).endswith(" 'Method'>")
