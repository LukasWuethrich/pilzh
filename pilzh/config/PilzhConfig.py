from dataclasses import dataclass

@dataclass
class AppConfig:
    name: str
    version: str

@dataclass
class SettingsConfig:
    port: str
    delay: int
    interval: int

@dataclass
class DatabaseConfig:
    protocol: str
    host: str
    port: str
    token: str
    org: str
    room: str

@dataclass
class PilzhConfig:
    app: AppConfig
    settings: SettingsConfig
    database: DatabaseConfig