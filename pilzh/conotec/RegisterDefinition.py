

class RegisterDefinition(object):
    def __init__(self, name: str, address: int, count = 1, unit = "", scaling = 1):
        self._name = name
        self._address = address
        self._count = count
        self._unit = unit
        self._scaling = scaling

    @property
    def name(self):
        return self._name

    @property
    def address(self):
        return self._address

    @property
    def count(self):
        return self._count

    @property
    def unit(self):
        return self._unit

    @property
    def scaling(self):
        return self._scaling