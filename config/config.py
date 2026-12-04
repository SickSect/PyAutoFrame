from os import path
from pathlib import Path

import yaml

CONFIG_DIR = Path(__file__).resolve().parent        # config/
STAND_DIR = CONFIG_DIR / "stand_env"                 # config/stand_env/ц

class StandConfig:
    def __init__(self, stand_name: str):
        self.stand = stand_name
        ## URL CONFIGS
        path = STAND_DIR / f"{stand_name}.yaml"
        if not path.exists():
            available = ", ".join(p.stem for p in STAND_DIR.glob("*.yaml"))
            raise FileNotFoundError(f"No config for '{stand_name}'. Available: {available}")
        with path.open(encoding="utf-8") as f:
            self.data = yaml.safe_load(f)
        ## CERTIFICATE CONFIG
        


    def __getitem__(self, item):
        value = self.data
        for part in item.split("."):
            value = value[part]
        return value