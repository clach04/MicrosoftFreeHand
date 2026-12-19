"""Stubs for the POSIX-only calls the web server makes, so `freehand web` starts on Windows.

A throwaway for looking at the browser interface on win32: it makes nothing work that needs a real POSIX shell or
process groups, it only stops the first crash. Imported at the top of `cli.main`, so a bare runtime import does not
get it. Add a name here each time the server dies on `AttributeError: module 'os' has no attribute ...`.
"""
from __future__ import annotations

import os
import sys


def install() -> None:
    if sys.platform != "win32":
        return
    # auth.home() tightens ~/.freehand to 0700, and only when it is ours: no uid here, so treat it as ours.
    if not hasattr(os, "getuid"):
        os.getuid = lambda: 0            # type: ignore[attr-defined]


install()
