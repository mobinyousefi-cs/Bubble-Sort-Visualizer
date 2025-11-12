#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
=========================================================================================================
Project: Bubble Sort Visualizer
File: main.py
Author: Mobin Yousefi (GitHub: https://github.com/mobinyousefi-cs)
Created: 2025-11-11
Updated: 2025-11-11
License: MIT License (see LICENSE file for details)
=========================================================================================================

Description:
Entry point for the Bubble Sort Visualizer application. Parses command-line
arguments (if provided) and starts the PyGame visualization loop.

Usage:
python -m bubble_sort_visualizer

Or, after installation:

bubble-sort-visualizer

Notes:
- The visualization itself is implemented in visualizer.BubbleSortVisualizer.
"""

from __future__ import annotations

import argparse

from .visualizer import BubbleSortVisualizer
from . import config


def parse_args() -> argparse.Namespace:
    """Parse command-line arguments for the visualizer.

    Returns
    -------
    argparse.Namespace
        Parsed command-line options.
    """

    parser = argparse.ArgumentParser(
        prog="bubble-sort-visualizer",
        description="Interactive Bubble Sort visualizer using PyGame.",
    )

    parser.add_argument(
        "--num-items",
        type=int,
        default=config.DEFAULT_NUM_ITEMS,
        help=(
            "Number of items (bars) to generate in the array. "
            f"Clamped to [{config.MIN_NUM_ITEMS}, {config.MAX_NUM_ITEMS}]."
        ),
    )

    return parser.parse_args()


def run() -> None:
    """Run the Bubble Sort visualizer with optional CLI configuration."""

    args = parse_args()
    app = BubbleSortVisualizer(num_items=args.num_items)
    app.run()


if __name__ == "__main__":  # pragma: no cover - manual execution
    run()