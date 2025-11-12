#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
=========================================================================================================
Project: Bubble Sort Visualizer
File: test_sorting.py
Author: Mobin Yousefi (GitHub: https://github.com/mobinyousefi-cs)
Created: 2025-11-11
Updated: 2025-11-11
License: MIT License (see LICENSE file for details)
=========================================================================================================

Description:
Unit tests for the Bubble Sort generator implementation.

Usage:
pytest

Notes:
- These tests ensure that the generator correctly sorts the input list without
  raising errors.
"""

from __future__ import annotations

import random

from bubble_sort_visualizer.sorting import bubble_sort_steps


def _run_sort(values: list[int]) -> list[int]:
    # Exhaust the generator to perform the complete sort.
    for _ in bubble_sort_steps(values):
        pass
    return values


def test_bubble_sort_sorts_random_list() -> None:
    data = [random.randint(0, 1000) for _ in range(64)]
    expected = sorted(data)

    result = _run_sort(data.copy())

    assert result == expected


def test_bubble_sort_handles_already_sorted_list() -> None:
    data = list(range(20))
    expected = list(range(20))

    result = _run_sort(data.copy())

    assert result == expected


def test_bubble_sort_handles_reverse_sorted_list() -> None:
    data = list(range(20, -1, -1))
    expected = sorted(data)

    result = _run_sort(data.copy())

    assert result == expected


def test_bubble_sort_handles_single_element() -> None:
    data = [42]
    expected = [42]

    result = _run_sort(data.copy())

    assert result == expected