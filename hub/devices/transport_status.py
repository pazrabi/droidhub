"""Снимок доступных маршрутов для HTTP API и MCP."""

from collections.abc import Iterable
from typing import Any


def bridge_has_capability(bridge: Any, method_name: str, device_id: str) -> bool:
    method = getattr(bridge, method_name, None)
    if not callable(method):
        return False
    try:
        return method(device_id) is True
    except Exception:
        return False


def tailscale_is_available(statuses: Iterable[Any], device_id: str) -> bool:
    return any(
        getattr(status, "id", "") == device_id and getattr(status, "online", False)
        for status in statuses
    )


def device_transport_status(
    bridge: Any, device_id: str, tailscale_available: bool,
) -> dict[str, bool | str]:
    usb_screen = bridge_has_capability(bridge, "supports_screen", device_id)
    usb_battery = bridge_has_capability(bridge, "supports_battery", device_id)
    return {
        "usb_screen_available": usb_screen,
        "usb_battery_available": usb_battery,
        "tailscale_available": tailscale_available,
        "transport": "usb" if usb_screen else ("tailscale" if tailscale_available else "offline"),
    }
