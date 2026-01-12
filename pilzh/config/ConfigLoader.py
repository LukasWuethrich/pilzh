import yaml
from pathlib import Path

from pilzh.config.PilzhConfig import PilzhConfig, SettingsConfig, AppConfig, DatabaseConfig

DEFAULT_CONFIG = {
    "app": {
        "name": "Pilzh",
        "version": "1.0.0",
    },
    "settings": {
        "port": "COM3",
        "interval": 10
    },
    "database": {
        "protocol": "http",
        "host": "localhost",
        "port": "8086",
        "token": "pilzh",
        "org": "pilzh",
        "room": "production1",
    }
}

class ConfigLoader(object):

    def __init__(self, path: str | Path):
        self._path = path
        self._config = None

    def load(self):
        path = Path(self._path)

        if not path.exists():
            raise FileNotFoundError(f'{self._path} does not exist')

        with open(self._path, "r") as f:
            try:
                data = yaml.safe_load(f)
                data = self._merge_config(DEFAULT_CONFIG, data)
                self._init_config(data)

            except yaml.YAMLError as e:
                raise ValueError(f'Error parsing {self._path}: {e}')

    def get_app_config(self) -> AppConfig:
        if self._config is None:
            raise RuntimeError('Configuration not loaded')

        return self._config.app

    def get_settings_config(self) -> SettingsConfig:
        if self._config is None:
            raise RuntimeError('Configuration not loaded')

        return self._config.settings

    def get_database_config(self) -> DatabaseConfig:
        if self._config is None:
            raise RuntimeError('Configuration not loaded')

        return self._config.database

    def _merge_config(self, base: dict, override: dict):
        merged = base.copy()
        for key, value in override.items():
            if isinstance(value, dict) and key in merged:
                merged[key] = self._merge_config(merged[key], value)
            else:
                merged[key] = value
        return merged

    def _init_config(self, data: dict):
        self._config = PilzhConfig(
            app=AppConfig(**data.get('app', {})),
            settings=SettingsConfig(**data.get('settings', {})),
            database=DatabaseConfig(**data.get('database', {})),
        )