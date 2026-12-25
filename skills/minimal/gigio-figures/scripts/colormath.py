"""Dependency-free color math: WCAG 2.1 contrast, APCA Lc perceptual contrast, OKLCH, and Machado (2009) CVD simulation."""

from __future__ import annotations

import math

_M1: tuple[tuple[float, float, float], ...] = (
    (0.4122214708, 0.5363325363, 0.0514459929),
    (0.2119034982, 0.6806995451, 0.1073969566),
    (0.0883024619, 0.2817188376, 0.6299787005),
)
_M2: tuple[tuple[float, float, float], ...] = (
    (0.2104542553, 0.7936177850, -0.0040720468),
    (1.9779984951, -2.4285922050, 0.4505937099),
    (0.0259040371, 0.7827717662, -0.8086757660),
)

# Machado, Oliveira, and Fernandes (2009) severity 1.0 linear-RGB matrices.
CVD: dict[str, tuple[tuple[float, float, float], ...]] = {
    "protan": (
        (0.152286, 1.052583, -0.204868),
        (0.114503, 0.786281, 0.099216),
        (-0.003882, -0.048116, 1.051998),
    ),
    "deutan": (
        (0.367322, 0.860646, -0.227968),
        (0.280085, 0.672501, 0.047413),
        (-0.011820, 0.042940, 0.968881),
    ),
    "tritan": (
        (1.255528, -0.076749, -0.178779),
        (-0.078411, 0.930809, 0.147602),
        (0.004733, 0.691367, 0.303900),
    ),
}


def _srgb_channels(color: str) -> tuple[float, float, float]:
    hex_str = color.lstrip("#")
    if len(hex_str) != 6:
        raise ValueError(f"expected 6-digit hex color, got {color!r}")
    return (
        int(hex_str[0:2], 16) / 255.0,
        int(hex_str[2:4], 16) / 255.0,
        int(hex_str[4:6], 16) / 255.0,
    )


def _mul(
    matrix: tuple[tuple[float, float, float], ...],
    vec: tuple[float, float, float],
) -> tuple[float, float, float]:
    r0 = sum(a * b for a, b in zip(matrix[0], vec))
    r1 = sum(a * b for a, b in zip(matrix[1], vec))
    r2 = sum(a * b for a, b in zip(matrix[2], vec))
    return (r0, r1, r2)


def linear(color: str) -> tuple[float, float, float]:
    """Convert a 6-digit hex sRGB color string into linear-light RGB channels in [0, 1]."""
    parts = _srgb_channels(color)
    conv = tuple(
        c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4 for c in parts
    )
    return (conv[0], conv[1], conv[2])


def _oklab(rgb: tuple[float, float, float]) -> tuple[float, float, float]:
    lms = _mul(_M1, rgb)
    lms_root = (
        max(lms[0], 0.0) ** (1.0 / 3.0),
        max(lms[1], 0.0) ** (1.0 / 3.0),
        max(lms[2], 0.0) ** (1.0 / 3.0),
    )
    return _mul(_M2, lms_root)


def oklch(color: str) -> tuple[float, float, float]:
    """Return (L, C, H_deg) in OKLCH for a 6-digit sRGB hex string."""
    lightness, a, b = _oklab(linear(color))
    return (lightness, math.hypot(a, b), math.degrees(math.atan2(b, a)) % 360.0)


def contrast(a: str, b: str = "#FFFFFF") -> float:
    """Compute the WCAG 2.1 contrast ratio (>= 1.0) between two 6-digit hex colors."""
    weights = (0.2126, 0.7152, 0.0722)
    ya = sum(w * c for w, c in zip(weights, linear(a)))
    yb = sum(w * c for w, c in zip(weights, linear(b)))
    return (max(ya, yb) + 0.05) / (min(ya, yb) + 0.05)


def apca_contrast(text_hex: str, bg_hex: str = "#FFFFFF") -> float:
    """Compute signed APCA-W3 (0.0.98G-4g) perceptual lightness contrast Lc in [-108, +106].

    Positive Lc = dark text on light background; negative Lc = light text on dark background.
    Body/label text targets |Lc| >= 60 (minimum >= 45 for large display / non-body labels).
    """
    tr, tg, tb = _srgb_channels(text_hex)
    br, bg, bb = _srgb_channels(bg_hex)
    yt = 0.2126729 * (tr ** 2.4) + 0.7151522 * (tg ** 2.4) + 0.0721750 * (tb ** 2.4)
    yb = 0.2126729 * (br ** 2.4) + 0.7151522 * (bg ** 2.4) + 0.0721750 * (bb ** 2.4)
    # Soft black clamp for near-zero luminance.
    if yt < 0.022:
        yt += (0.022 - yt) ** 1.414
    if yb < 0.022:
        yb += (0.022 - yb) ** 1.414
    if abs(yb - yt) < 0.0005:
        return 0.0
    if yb > yt:
        sapc = ((yb ** 0.56) - (yt ** 0.57)) * 1.14
        return 0.0 if sapc < 0.1 else (sapc - 0.027) * 100.0
    sapc = ((yb ** 0.65) - (yt ** 0.62)) * 1.14
    return 0.0 if sapc > -0.1 else (sapc + 0.027) * 100.0


def distance(a: str, b: str, vision: str | None = None) -> float:
    """Return 100 * Euclidean OKLab distance between two colors, optionally under CVD."""
    pair = [linear(a), linear(b)]
    if vision is not None:
        if vision not in CVD:
            raise ValueError(f"unknown CVD vision {vision!r}; expected one of {tuple(CVD)}")
        mat = CVD[vision]
        pair = [
            (
                min(1.0, max(0.0, v[0])),
                min(1.0, max(0.0, v[1])),
                min(1.0, max(0.0, v[2])),
            )
            for v in (_mul(mat, c) for c in pair)
        ]
    return 100.0 * math.dist(_oklab(pair[0]), _oklab(pair[1]))
