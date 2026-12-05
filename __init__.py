# SPDX-FileCopyrightText: 1977, 2005 Will Crowther and Don Woods; 2017 Eric S. Raymond; 2026 emkay-voice
# SPDX-License-Identifier: BSD-2-Clause

"""Colossal Cave: a voice adventure for ovos-skill-adventure.

The first text adventure of them all - Will Crowther and Don Woods'
Adventure, as kept in Eric S. Raymond's Open Adventure - told by voice, with
pictures and music: the well house, the grate, the bird and the snake, the
crystal bridge, XYZZY and PLUGH, and four treasures to bring home. The
adventure is data (adventure.json, locale/<lang>/adventure.json,
pictures/*.svg); ovos-skill-adventure finds it through the entry point
"ovos.adventure" and plays it.
"""
from pathlib import Path


def folder():
    """Where the adventure's files are."""
    return Path(__file__).resolve().parent
