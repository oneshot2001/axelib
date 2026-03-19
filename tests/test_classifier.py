"""Tests for device type classification."""

from axelib.discovery.classifier import classify_device
from axelib.models.device import DeviceType


def test_camera_p_series() -> None:
    assert classify_device("AXIS P3268-LVE") == DeviceType.CAMERA


def test_camera_q_series() -> None:
    assert classify_device("AXIS Q1786-LE") == DeviceType.CAMERA


def test_camera_m_series() -> None:
    assert classify_device("AXIS M3068-P") == DeviceType.CAMERA


def test_radar() -> None:
    assert classify_device("AXIS D2210-VE") == DeviceType.RADAR


def test_speaker() -> None:
    assert classify_device("AXIS C1410") == DeviceType.SPEAKER


def test_intercom() -> None:
    assert classify_device("AXIS A8207-VE") == DeviceType.INTERCOM


def test_strobe() -> None:
    assert classify_device("AXIS D4100-E") == DeviceType.STROBE


def test_unknown() -> None:
    assert classify_device("SomeOtherBrand Camera") == DeviceType.UNKNOWN


def test_case_insensitive() -> None:
    assert classify_device("axis p3268-lve") == DeviceType.CAMERA
