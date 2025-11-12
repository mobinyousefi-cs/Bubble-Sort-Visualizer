#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
=========================================================================================================
Project: Bubble Sort Visualizer
File: __init__.py
Author: Mobin Yousefi (GitHub: https://github.com/mobinyousefi-cs)
Created: 2025-11-11
Updated: 2025-11-11
License: MIT License (see LICENSE file for details)
=========================================================================================================

Description:
Package initializer for the Bubble Sort Visualizer project. Exposes high-level
APIs for running the visualizer and accessing sorting utilities.

Usage:
from bubble_sort_visualizer import run

Notes:
- The main entry point for CLI usage is defined in main.run().
"""

from .main import run  # noqa: F401
from .sorting import bubble_sort_steps  # noqa: F401