# fox8stc_read.py
"""
FOX8STC RS485 Leseskript
- Python 3.x
- Windows / PyCharm
- pymodbus 3.x
- Liest ein Beispiel-Holding-Register und dekodiert einen 32-Bit Wert
"""
import time
from time import sleep

from pilzh.config.ConfigLoader import ConfigLoader
from pilzh.conotec.Fox8STC import Fox8STC
from pilzh.conotec.RegisterDefinition import RegisterDefinition
from pilzh.database.InfluxConnector import InfluxConnector

CONFIG = 'config.yml'

registers = [
    RegisterDefinition(name = "Temperature", address = 0x0000, unit ="°C", scaling = 0.1),
    RegisterDefinition(name = "Humidity", address = 0x0001, unit ="%", scaling = 0.1),
    RegisterDefinition(name = "CO2", address = 0x0002, unit ="ppm", scaling = 1),
    RegisterDefinition(name = "Illumination", address = 0x0003, unit ="Lux", scaling = 1),
]

config = ConfigLoader(CONFIG)
config.load()

app = config.get_app_config()
print(f'Configuration for {app.name} with version {app.version} loaded.')

controller = Fox8STC(config.get_settings_config().port)
controller.open() ## todo can raise exceptions!

db_config = config.get_database_config()
database = InfluxConnector(
    db_config.protocol,
    db_config.host,
    db_config.port,
    db_config.token,
    db_config.org,
    db_config.room
)

database.connect()

if not database.is_connected():
    raise Exception('Database connection failed.')

# ==============================
# Register auslesen
# ==============================


for x in range(0, 10):
    delay = config.get_settings_config().delay
    sensor_data = []

    for register in registers:

        try:
            result = controller.read_input_register(register)
            sensor_data.append(result)

            print(result.__str__())
        except Exception as e:
            print(e)

        time.sleep(delay)

    database.write_sensor_data(sensor_data)

    interval = config.get_settings_config().interval
    delay = max(interval - len(registers) * delay, 5)
    now = time.gmtime()
    date_time = time.strftime('%d.%m.%Y %H:%M:%S', now)
    print(f'{date_time}: Delay for {delay} seconds...')

    time.sleep(interval)
    print("")

# ==============================
# Verbindung schließen
# ==============================
controller.close()

print("Connection closed.")
