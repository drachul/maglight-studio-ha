"""Start Maglight Studio with settings from the Home Assistant app options."""
import glob
import json
import logging
import os
import shutil

logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(name)s: %(message)s")
log = logging.getLogger("maglight.app")

OPTIONS = os.environ.get("OPTIONS_FILE", "/data/options.json")
HA_CONFIG = os.environ.get("HA_CONFIG_MOUNT", "/homeassistant")
APP_CONFIG = os.environ.get("APP_CONFIG_MOUNT", "/config")

try:
    with open(OPTIONS) as f:
        opts = json.load(f)
except FileNotFoundError:
    log.warning("%s not found; using defaults", OPTIONS)
    opts = {}


def opt(name, default=""):
    v = opts.get(name)
    return default if v is None else v


env = os.environ
env["DEVICE_ID"] = str(opt("device_id")).strip()
env["DEVICE_KEY"] = str(opt("device_key")).strip()
env["DEVICE_IP"] = str(opt("device_ip")).strip()
env["DEVICE_VERSION"] = str(opt("device_version", "3.5"))
env["MAGLIGHT_FAKE"] = "1" if opt("fake_device", False) else "0"
env["HA_SAVED_PATTERN_ENTITY"] = opt("saved_pattern_entity", "select.magnificent_lights_saved_pattern")
env["HA_RELOAD_ENTITY"] = opt("reload_entity", "light.magnificent_lights")

# Write the Tuya Local device file + package straight into HA's config folder
if opt("write_ha_config", True) and os.path.isdir(HA_CONFIG):
    env["HA_CONFIG_DIR"] = HA_CONFIG
else:
    env.pop("HA_CONFIG_DIR", None)

# Reload HA after export through the Supervisor proxy (no long-lived token needed)
token = env.get("SUPERVISOR_TOKEN", "")
if opt("auto_reload", True) and token:
    env["HA_URL"] = "http://supervisor/core"
    env["HA_TOKEN"] = token
else:
    env["HA_URL"] = env["HA_TOKEN"] = ""

# First-start import: a DEFAULT-DB-xx.db dropped into this app's config folder
# (/app_configs/<id>_maglight_studio on the host). That folder is mounted
# read-only and the app's database uses WAL mode, which SQLite can't open there
# (it needs to create a -shm file next to it), so import from a copy in /data.
seeds = sorted(glob.glob(os.path.join(APP_CONFIG, "DEFAULT-DB-*.db")))
env.pop("APP_LIBRARY_DB", None)
if seeds:
    data_dir = env.get("DATA_DIR", "/data")
    copy = os.path.join(data_dir, "seed-import.db")
    for leftover in glob.glob(copy + "*"):
        os.remove(leftover)
    try:
        shutil.copyfile(seeds[-1], copy)
        env["APP_LIBRARY_DB"] = copy
    except OSError as e:
        log.error("Can't read %s (%s); import it from the UI instead", seeds[-1], e)

if env["MAGLIGHT_FAKE"] == "1":
    log.info("Fake device mode: commands are only logged")
elif not (env["DEVICE_ID"] and env["DEVICE_KEY"] and env["DEVICE_IP"]):
    log.warning("Controller not configured: set device_id, device_key and device_ip in the app options")
log.info("HA config folder: %s; auto reload: %s; seed library: %s",
         env.get("HA_CONFIG_DIR") or "not written", "on" if env["HA_URL"] else "off",
         seeds[-1] if env.get("APP_LIBRARY_DB") else "none")

os.chdir("/srv")
os.execvp("uvicorn", ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8099",
                      "--no-access-log"])
