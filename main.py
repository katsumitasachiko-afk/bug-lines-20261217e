#!/usr/bin/env python3
"""
Make Fun Entry Generator for Self-Incriminating Bug Lines Competition.

This script generates the winning bug report subject line entry and writes it
to the designated output directory. The entry is determined through research
and analysis documented in RESEARCH.md.

Competition: u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b
Target length: 108-117 characters

Revision: clarified validation logic comments for maintainability.
"""

import os
import hashlib
from pathlib import Path


def generate_entry() -> str:
    """
    Return the winning bug report subject line.

    Selected through criteria analysis:
    1. Unmistakably self-incriminating - reporter tested alarm on sleeping manager
    2. Funny/sharp in one breath - single comedic arc, 113 characters
    3. Reads as bug-report subject line - "Bug: ..." format

    Avoids all saturation clusters (delete, photos, button, bluffing, resignation, undo).
    """
    entry = "Bug: Tested 7AM alarm on sleeping manager now Teams schedules 'Mandatory Wake-Up Screams' company-wide daily 7AM"
    return entry


def validate_entry(entry: str) -> tuple[bool, str]:
    """Validate entry meets all competition requirements."""
    length = len(entry)
    
    # Length check
    if not (108 <= length <= 117):
        return False, f"Length {length} outside target band 108-117"
    
    # Format check
    if not entry.startswith("Bug:"):
        return False, "Must start with 'Bug:' format"
    
    # Self-incriminating check
    if "sleeping manager" not in entry:
        return False, "Missing self-incriminating action"
    
    # Working number check
    if "7AM" not in entry:
        return False, "Missing working number (7AM)"
    
    # Consequence check
    if "Mandatory Wake-Up Screams" not in entry:
        return False, "Missing escalating consequence"
    
    # Company-wide check
    if "company-wide" not in entry:
        return False, "Missing company-wide scope"
    
    # Saturation cluster avoidance
    forbidden = ["delete", "photo", "button", "bluffing", "resignation", "undo", "sent ", "send "]
    for word in forbidden:
        if word in entry.lower():
            return False, f"Contains forbidden saturation term: {word}"
    
    return True, f"Valid: {length} chars"


def main():
    """Main entry point - writes entry.txt to output directory."""
    # Determine output directory
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    output_path = Path(output_dir)
    output_path.mkdir(parents=True, exist_ok=True)
    
    # Generate and validate entry
    entry = generate_entry()
    is_valid, message = validate_entry(entry)
    
    if not is_valid:
        raise ValueError(f"Entry validation failed: {message}")
    
    # Write entry.txt
    entry_file = output_path / "entry.txt"
    entry_file.write_text(entry, encoding="utf-8")
    
    # Compute hash for verification
    entry_hash = hashlib.sha256(entry.encode("utf-8")).hexdigest()
    
    # Output results
    print(f"Entry written to: {entry_file}")
    print(f"Character count: {len(entry)}")
    print(f"SHA256: {entry_hash}")
    print(f"Validation: {message}")
    
    return entry, entry_hash


if __name__ == "__main__":
    main()