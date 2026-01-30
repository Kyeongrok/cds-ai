"""스크린샷 캡처."""

from __future__ import annotations

import logging

import numpy as np
import win32gui
import win32ui
import win32con
from PIL import Image

from cds_ai.capture.window import WindowRect

logger = logging.getLogger(__name__)


def capture(rect: WindowRect) -> np.ndarray:
    """게임 윈도우 영역을 캡처하여 BGR numpy 배열로 반환한다."""
    hwnd = rect.hwnd
    left, top, width, height = rect.left, rect.top, rect.width, rect.height

    hwnd_dc = win32gui.GetWindowDC(hwnd)
    mfc_dc = win32ui.CreateDCFromHandle(hwnd_dc)
    save_dc = mfc_dc.CreateCompatibleDC()

    bitmap = win32ui.CreateBitmap()
    bitmap.CreateCompatibleBitmap(mfc_dc, width, height)
    save_dc.SelectObject(bitmap)

    save_dc.BitBlt((0, 0), (width, height), mfc_dc, (0, 0), win32con.SRCCOPY)

    bmp_info = bitmap.GetInfo()
    bmp_data = bitmap.GetBitmapBits(True)

    img = np.frombuffer(bmp_data, dtype=np.uint8)
    img = img.reshape((bmp_info["bmHeight"], bmp_info["bmWidth"], 4))

    # BGRA -> BGR
    img = img[:, :, :3]

    # 정리
    win32gui.DeleteObject(bitmap.GetHandle())
    save_dc.DeleteDC()
    mfc_dc.DeleteDC()
    win32gui.ReleaseDC(hwnd, hwnd_dc)

    return np.ascontiguousarray(img)


def capture_pil(rect: WindowRect) -> Image.Image:
    """PIL Image로 반환."""
    bgr = capture(rect)
    rgb = bgr[:, :, ::-1]
    return Image.fromarray(rgb)
