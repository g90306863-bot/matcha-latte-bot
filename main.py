#!/usr/bin/env python3
"""Write the final iced matcha latte entry."""
import os
from pathlib import Path

ENTRY = """For one iced matcha latte, sift 2 g ceremonial matcha into a cup. Add 30 g water and whisk until smooth and foamy; whisk in 8 g honey. Fill a glass with 120 g ice and 180 g cold milk, then slowly pour the matcha over the milk. Use water at about 75°C to keep the matcha from tasting bitter."""

def main():
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")

if __name__ == "__main__":
    main()
