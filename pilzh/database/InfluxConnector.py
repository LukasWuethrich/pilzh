from datetime import datetime, timezone
from typing import List

from influxdb_client import InfluxDBClient, WritePrecision
from influxdb_client.client.write_api import Point, SYNCHRONOUS

from pilzh.conotec.RegisterValue import RegisterValue


class InfluxConnector(object):
    def __init__(self, protocol, host, port, token, org, room):

        self._url = f'{protocol}://{host}:{port}'
        self._token = token
        self._org = org
        self._room = room

        self._client = None

    def connect(self):
        if self._client is not None:
            raise Exception('Already connected')

        self._client = InfluxDBClient(
            url=self._url,
            token=self._token,
            org=self._org)

        version = self._client.version()
        print(f'Connected to InfluxDB at {self._url} with version: {version}')

    def disconnect(self):
        if self._client is None:
            raise Exception('Not connected')

        self._client.close()

    def is_connected(self):
        if self._client is None:
            return False

        return self._client.ping()

    def write_sensor_data(self, data: List[RegisterValue]):
        self.__write('sensor_live', data)

    def __write(self, bucket: str, sensor_data: List[RegisterValue]):
        if self._client is None:
            raise Exception('Not connected')

        # create measurement point
        point = Point("measurement")
        point.tag("room", self._room)

        # add all sensor values
        for data in sensor_data:
            point.field(data.name, data.value)

        # add timestamp
        point.time(datetime.now(timezone.utc), WritePrecision.S)

        try:
            # write sensor data to influx db
            write_api = self._client.write_api(write_options=SYNCHRONOUS)
            write_api.write(bucket=bucket, org=self._org, record=point)
        except Exception as e:
            print(f'Failed to write to bucket {bucket}: {e}')

