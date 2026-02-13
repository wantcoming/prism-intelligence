import yaml
import os
from typing import Any, Dict

class ConfigManager:
    """Prism의 모든 설정을 관리하는 중앙 모듈"""
    
    _instance = None
    _config: Dict[str, Any] = {}

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super(ConfigManager, cls).__new__(cls)
            cls._instance._load_config()
        return cls._instance

    def _load_config(self):
        config_path = os.path.join(os.path.dirname(__file__), "..", "config", "settings.yaml")
        try:
            with open(config_path, "r", encoding="utf-8") as f:
                self._config = yaml.safe_load(f)
        except Exception as e:
            print(f"[!] 설정 파일을 로드하지 못했습니다. 기본값을 사용합니다. Error: {e}")
            self._config = {
                "brain": {"simulation_delay": 1.0},
                "lenses": {"analysis": 1.2, "logic": 1.0, "philosophy": 0.8, "mathematics": 1.1, "language": 0.9, "evolution": 0.7}
            }

    def get(self, key_path: str, default: Any = None) -> Any:
        """키 경로(예: 'brain.simulation_delay')를 통해 설정값을 가져옴"""
        keys = key_path.split(".")
        value = self._config
        for key in keys:
            if isinstance(value, dict) and key in value:
                value = value[key]
            else:
                return default
        return value

config = ConfigManager()
