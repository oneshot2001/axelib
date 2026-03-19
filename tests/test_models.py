"""Tests for device models."""

from axelib.models.device import DeviceInfo, DeviceType


def test_device_info_defaults() -> None:
    d = DeviceInfo(ip="192.168.1.10", model="AXIS P3268-LVE")
    assert d.ip == "192.168.1.10"
    assert d.model == "AXIS P3268-LVE"
    assert d.device_type == DeviceType.UNKNOWN
    assert d.serial == ""
    assert d.firmware == ""
    assert d.soc == ""
    assert d.address == "192.168.1.10"


def test_device_info_full() -> None:
    d = DeviceInfo(
        ip="10.0.0.1",
        model="AXIS Q1786-LE",
        full_name="AXIS Q1786-LE Network Camera",
        serial="ACCC8EAF1234",
        firmware="12.1.0",
        soc="ARTPEC-8",
        device_type=DeviceType.CAMERA,
    )
    assert d.full_name == "AXIS Q1786-LE Network Camera"
    assert d.serial == "ACCC8EAF1234"
    assert d.soc == "ARTPEC-8"
    assert d.device_type == DeviceType.CAMERA


def test_device_type_values() -> None:
    assert DeviceType.CAMERA == "camera"
    assert DeviceType.RADAR == "radar"
    assert DeviceType.SPEAKER == "speaker"
    assert DeviceType.INTERCOM == "intercom"
    assert DeviceType.STROBE == "strobe"
    assert DeviceType.MICROPHONE == "mic"
    assert DeviceType.UNKNOWN == "unknown"


def test_device_info_subclass() -> None:
    """Verify tool-specific subclassing works."""

    class TapctlDeviceInfo(DeviceInfo):
        scene_metadata_supported: bool = False
        mqtt_sources: list[str] = []

    d = TapctlDeviceInfo(
        ip="192.168.1.10",
        model="AXIS P3268-LVE",
        scene_metadata_supported=True,
        mqtt_sources=["com.axis.analytics_scene_description.v0.beta#1"],
    )
    assert d.scene_metadata_supported is True
    assert len(d.mqtt_sources) == 1
    assert d.address == "192.168.1.10"
