from pathlib import Path

BASE_DIR = Path("/sys/bus/w1/devices")


def find_sensor():
    """Find the first DS18B20 sensor connected."""

    devices = list(BASE_DIR.glob("28-*"))

    if not devices:
        raise RuntimeError("No DS18B20 sensor found.")

    return devices[0] / "w1_slave"


def read_temperature():
    """Read the temperature from the DS18B20."""

    device_file = find_sensor()

    with open(device_file) as f:
        lines = f.readlines()

    if not lines[0].strip().endswith("YES"):
        raise RuntimeError("Invalid temperature reading.")

    temperature = lines[1].split("t=")[1]

    return float(temperature) / 1000