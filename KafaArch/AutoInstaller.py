import importlib
import subprocess
import sys
import os
from KafaArch.settings import INSTALLED_APPS

def ensure_package_installed():
    for package_name in INSTALLED_APPS:
        try:
            importlib.import_module(package_name)
            print(f"{package_name} already installed")
        except ImportError:
            print(f"Installing {package_name}........................")
            subprocess.check_call([sys.executable, "-m", "pip", "install", package_name])
            importlib.invalidate_caches()
            os.execv(sys.executable, [sys.executable] + sys.argv)
