class RegisterValue(object):
    def __init__(self, name: str, value: float, unit: str):
        self._name = name
        self._value = value
        self._unit = unit

    def __str__(self):
        return f'{self._name:<15}: {self._value:.2f}{self._unit}'

    @property
    def name(self) -> str:
        return self._name

    @property
    def value(self) -> float:
        return self._value

    @property
    def unit(self) -> str:
        return self._unit

