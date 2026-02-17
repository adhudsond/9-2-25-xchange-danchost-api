import importlib
import os
import threading

from dotenv import load_dotenv

env_loaded = {"loaded": False}
lock = threading.Lock()

def set_env_loaded():
    with lock:
        env_loaded.setdefault("loaded",  True)

def get_env_loaded():
    with lock:
        return env_loaded.get("loaded",  False)

def load_env(env:str | None = None):
    if not get_env_loaded():
        _env = env if env else os.environ.get('APP_ENV', 'prod')
        env_file_name =  '.env' if _env ==  'prod' else f".{_env}.env"
        project_dir: str = os.path.dirname(importlib.import_module('app').__path__[0]) #type:ignore
        env_file_path = os.path.join(project_dir, f".env/{env_file_name}")
        if not os.path.exists(env_file_path):
            raise FileNotFoundError(env_file_path)
        load_dotenv(env_file_path)
        set_env_loaded()
