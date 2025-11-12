#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
=========================================================================================================
Project: Bubble Sort Visualizer
File: sorting.py
Author: Mobin Yousefi (GitHub: https://github.com/mobinyousefi-cs)
Created: 2025-11-11
Updated: 2025-11-11
License: MIT License (see LICENSE file for details)
=========================================================================================================

Description:
Implements the Bubble Sort algorithm as a generator that yields the current
state after each comparison (and potential swap). This design allows the
visualization layer to remain simple and deterministic.

Usage:
from bubble_sort_visualizer.sorting import bubble_sort_steps

for state in bubble_sort_steps(values):
    values, i, j, swapped, comparisons, swaps, current_pass = state
    # Feed the state into a visualizer.

Notes:
- The function mutates the list in-place, mirroring typical in-place sorting
  algorithms used in practice.
"""

from __future__ import annotations

from collections.abc import Generator
from typing import List, Tuple


Array = List[int]


def bubble_sort_steps(values: Array) -> Generator[Tuple[Array, int, int, bool, int, int, int], None, None]:
    """Yield step-by-step state for Bubble Sort.

    Parameters
    ----------
    values:
        List of integers to sort. The list is mutated in-place.

    Yields
    ------
    tuple
        A tuple containing:
        - values (Array): Current list of values (mutated in-place).
        - i (int): Index of the outer loop (current pass).
        - j (int): Index of the inner loop (current comparison position).
        - swapped (bool): Whether a swap occurred in this step.
        - comparisons (int): Total number of comparisons so far.
        - swaps (int): Total number of swaps so far.
        - current_pass (int): Current pass number (starting at 0).
    """

    n = len(values)
    comparisons = 0
    swaps = 0

    if n <= 1:
        # Still yield a trivial state for visualization consistency.
        yield values, 0, 0, False, comparisons, swaps, 0
        return

    for i in range(n):
        swapped_in_pass = False
        for j in range(0, n - i - 1):
            comparisons += 1
            swapped = False

            if values[j] > values[j + 1]:
                values[j], values[j + 1] = values[j + 1], values[j]
                swaps += 1
                swapped = True
                swapped_in_pass = True

            yield values, i, j, swapped, comparisons, swaps, i

        # Optimization: if no swaps occurred in this pass, list is sorted.
        if not swapped_in_pass:
            break

    # Final state – indices are set to sentinel values (-1) to indicate completion.
    yield values, -1, -1, False, comparisons, swaps, i