import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def resource_path(*parts):
    return os.path.join(BASE_DIR, *parts)
