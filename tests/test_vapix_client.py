"""Tests for VAPIX client."""

import pytest
from aioresponses import aioresponses

from axelib.vapix.client import VapixClient, VapixError


@pytest.mark.asyncio
async def test_get_basic_device_info() -> None:
    """Test successful BDI query with digest auth."""
    with aioresponses() as m:
        # First request: 401 with digest challenge
        m.post(
            "http://192.168.1.10/axis-cgi/basicdeviceinfo.cgi",
            status=401,
            headers={
                "WWW-Authenticate": 'Digest realm="AXIS_ACCC8EAF1234", nonce="abc123", qop="auth"'
            },
        )
        # Second request: success with auth header
        m.post(
            "http://192.168.1.10/axis-cgi/basicdeviceinfo.cgi",
            payload={
                "data": {
                    "propertyList": {
                        "ProdShortName": "AXIS P3268-LVE",
                        "ProdFullName": "AXIS P3268-LVE Network Camera",
                        "SerialNumber": "ACCC8EAF1234",
                        "Version": "12.1.0",
                        "Soc": "ARTPEC-8",
                    }
                }
            },
        )

        async with VapixClient(ip="192.168.1.10", password="pass123") as client:
            result = await client.get_basic_device_info()

        assert result["data"]["propertyList"]["ProdShortName"] == "AXIS P3268-LVE"
        assert result["data"]["propertyList"]["SerialNumber"] == "ACCC8EAF1234"


@pytest.mark.asyncio
async def test_auth_failure() -> None:
    """Test that bad credentials raise VapixError."""
    with aioresponses() as m:
        m.post(
            "http://192.168.1.10/axis-cgi/basicdeviceinfo.cgi",
            status=401,
            headers={
                "WWW-Authenticate": 'Digest realm="AXIS", nonce="abc", qop="auth"'
            },
        )
        # Second attempt also 401 (wrong password)
        m.post(
            "http://192.168.1.10/axis-cgi/basicdeviceinfo.cgi",
            status=401,
        )

        async with VapixClient(ip="192.168.1.10", password="wrong") as client:
            with pytest.raises(VapixError, match="Authentication failed"):
                await client.get_basic_device_info()


@pytest.mark.asyncio
async def test_get_request() -> None:
    """Test a simple GET that returns 200 without auth."""
    with aioresponses() as m:
        m.get(
            "http://192.168.1.10/config/rest/best-snapshot/v1",
            payload={"data": {"enabled": True, "margin": True}},
        )

        async with VapixClient(ip="192.168.1.10") as client:
            result = await client.get("/config/rest/best-snapshot/v1")

        assert result["data"]["enabled"] is True


@pytest.mark.asyncio
async def test_patch_request() -> None:
    """Test PATCH method (used by tapctl for best-snapshot)."""
    with aioresponses() as m:
        m.patch(
            "http://192.168.1.10/config/rest/best-snapshot/v1",
            payload={"data": {"enabled": True, "margin": True}},
        )

        async with VapixClient(ip="192.168.1.10") as client:
            result = await client.patch(
                "/config/rest/best-snapshot/v1",
                data='{"data": {"enabled": true, "margin": true}}',
            )

        assert result["data"]["enabled"] is True


@pytest.mark.asyncio
async def test_delete_request() -> None:
    """Test DELETE method (used by tapctl for publisher removal)."""
    with aioresponses() as m:
        m.delete(
            "http://192.168.1.10/config/rest/analytics-mqtt/v1beta/publishers/pub-1",
            payload={"status": "ok"},
        )

        async with VapixClient(ip="192.168.1.10") as client:
            result = await client.delete(
                "/config/rest/analytics-mqtt/v1beta/publishers/pub-1"
            )

        assert result["status"] == "ok"
