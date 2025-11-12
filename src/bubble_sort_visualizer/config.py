#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
=========================================================================================================
Project: Bubble Sort Visualizer
File: config.py
Author: Mobin Yousefi (GitHub: https://github.com/mobinyousefi-cs)
Created: 2025-11-11
Updated: 2025-11-11
License: MIT License (see LICENSE file for details)
=========================================================================================================

Description:
Central configuration for the Bubble Sort Visualizer, including colors, window
size, and algorithm parameters.

Usage:
from bubble_sort_visualizer import config

Notes:
- Tweak these values to change the appearance and default behavior.
"""

# Window configuration
WINDOW_WIDTH: int = 1024
WINDOW_HEIGHT: int = 640
WINDOW_TITLE: str = "Bubble Sort Visualizer"

# Layout configuration
TOP_MARGIN: int = 80
SIDE_MARGIN: int = 40

# Bar / drawing configuration
BACKGROUND_COLOR: tuple[int, int, int] = (18, 18, 18)
BAR_COLOR: tuple[int, int, int] = (52, 152, 219)
BAR_COLOR_ACTIVE: tuple[int, int, int] = (231, 76, 60)
BAR_COLOR_SECONDARY: tuple[int, int, int] = (46, 204, 113)
BAR_COLOR_DONE: tuple[int, int, int] = (155, 89, 182)
TEXT_COLOR: tuple[int, int, int] = (236, 240, 241)

# Sorting configuration
DEFAULT_NUM_ITEMS: int = 64
MIN_NUM_ITEMS: int = 8
MAX_NUM_ITEMS: int = 256

# Visualization configuration
FPS: int = 60
DEFAULT_STEPS_PER_FRAME: int = 1
MIN_STEPS_PER_FRAME: int = 1
MAX_STEPS_PER_FRAME: int = 20

FONT_NAME: str | None = None  # Use pygame default font
FONT_SIZE_SMALL: int = 18
FONT_SIZE_LARGE: int = 22