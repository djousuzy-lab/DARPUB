import json
import os

DEFAULTS = {
    "first_run_done": False,
    "legal_accepted": False,
    "theme": "dark",
    "langue": "fr",
}

def config_path():
    base = os.path.join(os.environ.get("APPDATA", os.path.expanduser("~")), "DARPUB")
    os.makedirs(base, exist_ok=True)
    return os.path.join(base, "config.json")

def load_config():
    p = config_path()
    if os.path.exists(p):
        try:
            with open(p, "r", encoding="utf-8") as f:
                data = json.load(f)
            d = dict(DEFAULTS)
            d.update(data)
            return d
        except Exception:
            pass
    return dict(DEFAULTS)

def save_config(cfg):
    with open(config_path(), "w", encoding="utf-8") as f:
        json.dump(cfg, f, ensure_ascii=False, indent=2)
