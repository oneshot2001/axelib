# axelib

Shared Python library for Axis camera CLI tools — VAPIX client, network scanner, device models, and manifest utilities.

## Install

```bash
pip install axelib
```

## Usage

```python
from axelib.vapix import VapixClient
from axelib.discovery import scan_subnet, classify_device
from axelib.manifest import load_yaml

# Scan for Axis cameras
devices = await scan_subnet("192.168.1.0/24", username="root", password="pass")

# Query a specific camera
async with VapixClient(ip="192.168.1.10", password="pass") as client:
    info = await client.get_basic_device_info()

# Load a YAML manifest with env var interpolation
data = load_yaml("site.yaml")
```

## Used By

- [e2ectl](https://github.com/oneshot2001/e2ectl) — Edge-to-edge device pairing
- [tapctl](https://github.com/oneshot2001/tapctl) — Scene Metadata streaming
