from pymodbus.client.serial import ModbusSerialClient

from pilzh.conotec.RegisterValue import RegisterValue
from pilzh.conotec.RegisterDefinition import RegisterDefinition
from pilzh.error.PilzhException import PilzhException


class Fox8STC(object):
    # ==============================
    # Configuration
    # ==============================
    BAUDRATE = 9600
    STOPBITS = 1
    PARITY = 'N'
    BYTESIZE = 8
    TIMEOUT = 1  # [s]

    UNIT_ID = 1  # Modbus address of FOX8STC

    def __init__(self, port):
        self.client = ModbusSerialClient(
            port=port,
            baudrate=self.BAUDRATE,
            stopbits=self.STOPBITS,
            parity=self.PARITY,
            bytesize=self.BYTESIZE,
            timeout=self.TIMEOUT
        )

    def open(self):
        if not self.client.connect():
            raise IOError('Connection failed.')

        self.client.unit_id = self.UNIT_ID

    def close(self):
        self.client.close()

    def read_input_register(self, register: RegisterDefinition) -> RegisterValue:
        if not self.client.connect():
            raise IOError('No connection')

        result = self.client.read_input_registers(
            address=register.address,
            count=register.count,
        )

        if result.isError():
            raise PilzhException('Input register error.', result)

        value = result.registers[0] * register.scaling

        return RegisterValue(register.name, value, register.unit)