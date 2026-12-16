"""Чтение экрана через активный USB-мост."""

import asyncio
from typing import Any

from hub.devices.usb_screen import format_usb_screenshot


async def read_usb_screen(bridge: Any, device_id: str, max_width: int) -> tuple[bytes, int, int]:
    """Возвращает JPEG и исходные размеры кадра, полученного от USB-моста."""
    png = await bridge.screenshot(device_id)
    return await asyncio.to_thread(format_usb_screenshot, png, max_width)
