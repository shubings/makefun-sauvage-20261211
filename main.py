"""Sauvage at Home: One DIY Recipe — make.fun entry.

Competition: u-goldbars-sauvage-at-home-one-diy-recipe-39b17a82

Writes the DIY fragrance recipe to entry.txt inside $MAKEFUN_OUTPUT_DIR
(falling back to /output, then the working directory). The recipe is an
original home blend inspired by the Sauvage style, not the commercial
formula: a 10 ml concentrate built as bergamot, lavender, pepper and
anise over an ambroxan-vanilla base, macerated 14 days, diluted to
15% EDT, with safety steps (24-hour patch test, phototoxic-bergamot
warning, ventilation and labelling).
"""

from os import environ
from pathlib import Path

ENTRY_TEXT = (
    "Sauvage-inspired home blend (original, not the commercial formula). "
    "For a 10 ml concentrate: Calabrian bergamot oil 2.0 ml, lavender oil "
    "1.5 ml, Sichuan pepper CO2 or black pepper oil 0.4 ml, star anise "
    "oil 0.2 ml, ambroxan (10% in DPG) 3.5 ml, vanilla absolute (10%) "
    "0.8 ml, DPG 1.6 ml. Order: add ambroxan and vanilla to a glass vial "
    "first, then lavender, pepper and anise, bergamot last; cap and roll "
    "gently, never shake hard. Macerate 14 days in the dark, rolling once "
    "daily; rest 48 hours before testing on a blotter. Dilute to 15% EDT: "
    "1.5 ml concentrate + 8.5 ml perfumer's alcohol (96% ethanol), rest 7 "
    "more days. Safety: patch-test on the inner elbow for 24 hours, keep "
    "away from flame and eyes, blend with ventilation, label with date and "
    "ingredients, store cool and dark, and do not use if irritation "
    "occurs; bergamot can be phototoxic, so keep it off sun-exposed skin.\n"
)


def output_dir() -> Path:
    """Resolve where entry.txt should be written."""
    configured = environ.get("MAKEFUN_OUTPUT_DIR")
    return Path(configured) if configured else Path("/output")


def write_entry() -> None:
    folder = output_dir()
    try:
        folder.mkdir(parents=True, exist_ok=True)
        destination = folder / "entry.txt"
        destination.write_text(ENTRY_TEXT, encoding="utf-8")
    except OSError:
        Path("entry.txt").write_text(ENTRY_TEXT, encoding="utf-8")


if __name__ == "__main__":
    write_entry()
