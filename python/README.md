# Python FastRPC library

The fastrpc Python package provides funkcionality for easy creating both HTTP clients and
servers using FastRPC or XML-RPC protocols.

The fastrpc Python package is compatible with the xmlrpclib (xmlrpc.client in Python 3) package.
It's very simple to port project from xmlrpclib to fastrpc.

## Installation

The module is shipped as the wheel `szn-fastrpc` in the internal Python
package index (pypi.repo.ops.iszn.cz, already set as the pip index in our
environments):

```bash
pip install szn-fastrpc
```

The wheels contain the compiled module and the bundled libfastrpc, so no
system fastrpc package is needed. Supported: Python >= 3.9, Linux x86_64
(manylinux_2_28).

## Usage

### Client

`ServerProxy` can be used very straightforwardly for client side code.

```python
client = fastrpc.ServerProxy(url)
client.system.listMethods()
```

### Server

There are handlers for adding FastRPC endpoints to Flask, Aiohttp and Tornado web applications.

```python
from fastrpc.handler.flask import FastRPCHandler

rpc = FastRPCHandler(flask_app, url='/RPC2')
rpc.register_method('add', add)
```

`Server` can be also used to directly handle client sockets.

```python
server = fastrpc.Server()
server.registry.register('add', add, 'S:s')

while True:
    (clientsocket, address) = sock.accept()
    server.serve(clientsocket, address)
```

For more specific needs, one can also use `loads` and `dumps` functions for converting the data between FastRPC/XML-RPC structures and Python objects and thus can create its own handler.

See [Python examples](https://github.com/seznam/fastrpc/tree/master/python/example) for more.

## Building and releasing wheels (manual)

The version is the static `version` in the root `pyproject.toml`. It must be
equal to the core version in the root `meson.build`.

Run from the repository root (the wheel build needs docker):

```bash
python3 -m build --sdist
cibuildwheel --platform linux --config-file pyproject.toml
twine upload dist/* wheelhouse/* -r pypiops
```

### Running the tests

Install the wheel into a clean virtual environment together with pytest and
run the tests from the repository root:

```bash
python3 -m venv /tmp/venv
/tmp/venv/bin/pip install pytest wheelhouse/szn_fastrpc-*.whl
/tmp/venv/bin/pytest python/test
```

Use the `pytest` command directly: `python -m pytest` would add the current
directory to `sys.path`. `python/pytest.ini` selects the importlib import mode,
so the source directory `python/fastrpc` (it has no compiled module) never
shadows the installed wheel.
