"""
config.py

Configuration settings for the VisiDiff command-line utility.

This module defines default values for display options, colors, and
other parameters that control how VisiDiff compares and presents
differences between text files. These settings can often be
overridden via command-line arguments when running the utility.
"""

class VisiDiffConfig:
    """
    Encapsulates all default configuration settings for VisiDiff.

    Attributes:
        CONTEXT_LINES (int): Number of common lines to show around a diff block.
                             A value of 0 means only differing lines are shown.
        SHOW_LINE_NUMBERS (bool): If True, line numbers are displayed for each line.
        TAB_SIZE (int): The number of spaces to use when expanding tab characters.
        DEFAULT_ENCODING (str): The default character encoding for input files.

        STYLE_SAME (str): Rich-compatible style string for identical lines.
        STYLE_ADDED (str): Rich-compatible style string for lines added to the new file.
        STYLE_DELETED (str): Rich-compatible style string for lines deleted from the old file.
        STYLE_MODIFIED_OLD (str): Rich-compatible style string for modified text in the old file.
        STYLE_MODIFIED_NEW (str): Rich-compatible style string for modified text in the new file.
        STYLE_HEADER (str): Rich-compatible style string for file headers and metadata.
        STYLE_LINE_NUMBER (str): Rich-compatible style string for line number columns.

        SHOW_UNIFIED (bool): If True, display diff in a unified format instead of side-by-side.
                             (VisiDiff primarily focuses on side-by-side, so this defaults to False).
    """

    # --- Display Options ---
    CONTEXT_LINES: int = 3
    SHOW_LINE_NUMBERS: bool = True
    TAB_SIZE: int = 4
    DEFAULT_ENCODING: str = "utf-8"

    # --- Colors and Styles (Rich-compatible strings) ---
    STYLE_SAME: str = "dim white"
    STYLE_ADDED: str = "green"
    STYLE_DELETED: str = "red"
    STYLE_MODIFIED_OLD: str = "yellow"
    STYLE_MODIFIED_NEW: str = "cyan"
    STYLE_HEADER: str = "bold blue"
    STYLE_LINE_NUMBER: str = "dim black"

    # --- Diff Format Options ---
    # VisiDiff's primary goal is side-by-side, so unified is an alternative.
    SHOW_UNIFIED: bool = False

# Note: For strict immutability, one could use a dataclass with frozen=True.
# Example:
# from dataclasses import dataclass
# @dataclass(frozen=True)
# class VisiDiffConfig:
#     CONTEXT_LINES: int = 3
#     # ...
#
# However, a simple class with static attributes serves the purpose of
# providing a central place for default configurations and is perfectly
# acceptable for this use case.