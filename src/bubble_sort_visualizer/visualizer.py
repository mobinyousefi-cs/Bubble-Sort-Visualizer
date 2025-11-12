#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
=========================================================================================================
Project: Bubble Sort Visualizer
File: visualizer.py
Author: Mobin Yousefi (GitHub: https://github.com/mobinyousefi-cs)
Created: 2025-11-11
Updated: 2025-11-11
License: MIT License (see LICENSE file for details)
=========================================================================================================

Description:
PyGame-based visualization layer for the Bubble Sort algorithm. Responsible
for initializing the window, drawing bars, handling keyboard input, and
stepping through the sorting generator.

Usage:
from bubble_sort_visualizer.visualizer import BubbleSortVisualizer

BubbleSortVisualizer().run()

Notes:
- All algorithmic logic is delegated to sorting.bubble_sort_steps.
"""

from __future__ import annotations

import random
from dataclasses import dataclass
from typing import Optional

import pygame

from . import config
from .sorting import Array, bubble_sort_steps


@dataclass
class SortState:
    """Represents the current state of the Bubble Sort animation."""

    values: Array
    i: int
    j: int
    swapped: bool
    comparisons: int
    swaps: int
    current_pass: int


class BubbleSortVisualizer:
    """Encapsulates the PyGame visualization loop and state."""

    def __init__(self, num_items: int | None = None) -> None:
        if num_items is None:
            num_items = config.DEFAULT_NUM_ITEMS

        clamped = max(config.MIN_NUM_ITEMS, min(config.MAX_NUM_ITEMS, num_items))
        self.num_items: int = clamped

        # Sorting-related state
        self.values: Array = []
        self.sort_generator = None
        self.state: Optional[SortState] = None
        self.is_sorting: bool = False
        self.is_paused: bool = False
        self.steps_per_frame: int = config.DEFAULT_STEPS_PER_FRAME

        # PyGame-related state
        self.screen: Optional[pygame.Surface] = None
        self.clock: Optional[pygame.time.Clock] = None
        self.font_small: Optional[pygame.font.Font] = None
        self.font_large: Optional[pygame.font.Font] = None

    # ------------------------------------------------------------------
    # Initialization
    # ------------------------------------------------------------------
    def init_pygame(self) -> None:
        """Initialize PyGame and create the main window."""

        pygame.init()
        pygame.display.set_caption(config.WINDOW_TITLE)

        self.screen = pygame.display.set_mode((config.WINDOW_WIDTH, config.WINDOW_HEIGHT))
        self.clock = pygame.time.Clock()

        self.font_small = pygame.font.Font(config.FONT_NAME, config.FONT_SIZE_SMALL)
        self.font_large = pygame.font.Font(config.FONT_NAME, config.FONT_SIZE_LARGE)

        self._reset_values()

    # ------------------------------------------------------------------
    # Core control methods
    # ------------------------------------------------------------------
    def _reset_values(self) -> None:
        """Generate a new random dataset and reset the sort state."""

        self.values = [random.randint(5, 100) for _ in range(self.num_items)]
        self.sort_generator = bubble_sort_steps(self.values)
        self.state = SortState(self.values, 0, 0, False, 0, 0, 0)
        self.is_sorting = False
        self.is_paused = False

    def _start_sorting(self) -> None:
        """Begin the sorting animation."""

        if not self.is_sorting:
            self.is_sorting = True
            self.is_paused = False

    def _toggle_pause(self) -> None:
        """Toggle pause/resume state of the animation."""

        if self.is_sorting:
            self.is_paused = not self.is_paused

    def _adjust_speed(self, delta: int) -> None:
        """Adjust the number of generator steps executed per frame."""

        self.steps_per_frame = max(
            config.MIN_STEPS_PER_FRAME,
            min(config.MAX_STEPS_PER_FRAME, self.steps_per_frame + delta),
        )

    # ------------------------------------------------------------------
    # Main loop
    # ------------------------------------------------------------------
    def run(self) -> None:
        """Run the main PyGame loop."""

        self.init_pygame()
        assert self.screen is not None
        assert self.clock is not None

        running = True
        while running:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False
                elif event.type == pygame.KEYDOWN:
                    running = self._handle_keydown(event)

            self._update_sort()
            self._draw()

            pygame.display.flip()
            self.clock.tick(config.FPS)

        pygame.quit()

    # ------------------------------------------------------------------
    # Event handling
    # ------------------------------------------------------------------
    def _handle_keydown(self, event: pygame.event.Event) -> bool:
        """Handle keydown events.

        Returns
        -------
        bool
            False if the main loop should exit, True otherwise.
        """

        if event.key == pygame.K_ESCAPE:
            return False
        if event.key == pygame.K_r:
            self._reset_values()
        elif event.key == pygame.K_s:
            self._start_sorting()
        elif event.key == pygame.K_SPACE:
            self._toggle_pause()
        elif event.key == pygame.K_UP:
            self._adjust_speed(+1)
        elif event.key == pygame.K_DOWN:
            self._adjust_speed(-1)

        return True

    # ------------------------------------------------------------------
    # Sorting step update
    # ------------------------------------------------------------------
    def _update_sort(self) -> None:
        """Advance the sorting generator if sorting is active."""

        if not self.is_sorting or self.is_paused or self.sort_generator is None:
            return

        for _ in range(self.steps_per_frame):
            try:
                values, i, j, swapped, comparisons, swaps, current_pass = next(self.sort_generator)
            except StopIteration:
                # Sorting completed.
                self.is_sorting = False
                break
            else:
                self.state = SortState(values, i, j, swapped, comparisons, swaps, current_pass)

    # ------------------------------------------------------------------
    # Drawing helpers
    # ------------------------------------------------------------------
    def _draw(self) -> None:
        """Draw the current frame."""

        assert self.screen is not None
        assert self.state is not None
        assert self.font_small is not None
        assert self.font_large is not None

        self.screen.fill(config.BACKGROUND_COLOR)

        # Draw bars
        self._draw_bars()

        # Draw UI overlay text
        lines = self._build_status_lines()
        self._draw_text_block(lines)

    def _draw_bars(self) -> None:
        """Render the array as a collection of vertical bars."""

        assert self.screen is not None
        assert self.state is not None

        values = self.state.values
        n = len(values)

        if n == 0:
            return

        available_width = config.WINDOW_WIDTH - 2 * config.SIDE_MARGIN
        bar_width = max(1, available_width // n)
        max_value = max(values) if values else 1
        vertical_scale = (config.WINDOW_HEIGHT - config.TOP_MARGIN - 40) / max_value

        for index, value in enumerate(values):
            x = config.SIDE_MARGIN + index * bar_width
            bar_height = int(value * vertical_scale)
            y = config.WINDOW_HEIGHT - bar_height

            color = config.BAR_COLOR

            if self.state.i == -1 and self.state.j == -1:
                color = config.BAR_COLOR_DONE
            elif index == self.state.j or index == self.state.j + 1:
                color = config.BAR_COLOR_ACTIVE if self.state.swapped else config.BAR_COLOR_SECONDARY

            rect = pygame.Rect(x, y, bar_width, bar_height)
            pygame.draw.rect(self.screen, color, rect)

    def _build_status_lines(self) -> list[str]:
        """Build lines of status text to render at the top of the screen."""

        assert self.state is not None

        lines: list[str] = []
        lines.append("Bubble Sort Visualizer – Press S to start, R to randomize, ESC to quit")

        if self.is_sorting:
            if self.is_paused:
                status = "STATUS: paused"
            else:
                status = "STATUS: sorting"
        else:
            if self.state.i == -1 and self.state.j == -1:
                status = "STATUS: finished"
            else:
                status = "STATUS: idle"

        lines.append(
            f"{status} | Items: {len(self.state.values)} | "
            f"Pass: {max(self.state.current_pass, 0)} | "
            f"Comparisons: {self.state.comparisons} | Swaps: {self.state.swaps} | "
            f"Speed (steps/frame): {self.steps_per_frame}"
        )

        return lines

    def _draw_text_block(self, lines: list[str]) -> None:
        """Render a list of text lines at the top of the window."""

        assert self.screen is not None
        assert self.font_small is not None

        x = config.SIDE_MARGIN
        y = 16

        for line in lines:
            surface = self.font_small.render(line, True, config.TEXT_COLOR)
            self.screen.blit(surface, (x, y))
            y += surface.get_height() + 4