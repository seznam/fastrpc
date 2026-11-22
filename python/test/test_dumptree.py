from fastrpc import dumpTree


class HashObject(object):
    def __init__(self, name):
        self.name = name

    def __hash__(self):
        return hash((self.name))


def test_hide_sensitive_names():
    """Values of the sensitive names are hidden."""
    value = {'extremely-long-key-name': 'sensitive-content'}
    level = 3
    names = {'extremely-long-key-name': 1}
    pos = 0

    assert '{"extremely-...": -hidden-}' == dumpTree(value, level, names, pos)


def test_hide_sensitive_pos():
    """Values at the sensitive positions are hidden."""
    value = ['one', 'two', 'three', 'four']
    level = 3
    names = {'extremely-long-key-name': 1}
    pos = int('1010', 2)

    assert '("one", -hidden-, "three", -hidden-)' \
        == dumpTree(value, level, names, pos)


def test_dict_key_types():
    """Dict keys of various types are dumped."""
    level = 3
    names = {}
    pos = 0

    assert '{true: "first"}' == dumpTree({True: 'first'}, level, names, pos)
    assert '{false: "second"}' == dumpTree({False: 'second'}, level, names, pos)
    assert '{3: "third"}' == dumpTree({3: 'third'}, level, names, pos)
    assert '{4.2: "fourth"}' == dumpTree({4.2: 'fourth'}, level, names, pos)
    assert '{"5": "fifth"}' == dumpTree({'5': 'fifth'}, level, names, pos)
    hash_object = HashObject('sixth')
    assert '{' + str(hash_object) + ': "sixth"}' \
        == dumpTree({hash_object: 'sixth'}, level, names, pos)
