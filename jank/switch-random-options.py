#!/usr/bin/env python3

# Copyright (c) 2026 McEndu.
#
# This program is free software: you can redistribute it and/or modify
# it under the terms of the GNU General Public License as published by
# the Free Software Foundation, either version 3 of the License, or
# (at your option) any later version.

# This program is distributed in the hope that it will be useful,
# but WITHOUT ANY WARRANTY; without even the implied warranty of
# MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
# GNU General Public License for more details.

# You should have received a copy of the GNU General Public License
# along with this program.  If not, see <https://www.gnu.org/licenses/>.

"""
Change hitboxes for Random and Options buttons depending on aspect ratio.
"""

from argparse import ArgumentParser
import sys
import xml.etree.ElementTree as etree

if __name__ == "__main__":
    argparser = ArgumentParser(
        description="Generate a songselect-bottom for a specific aspect ratio.",
        exit_on_error=True,
    )
    argparser.add_argument("-w", "--screen-width", type=int, default=1024)
    argparser.add_argument("input")
    argparser.add_argument("output")

    args = argparser.parse_args()

    tree = etree.parse(args.input)
    root = tree.getroot()

    if root is None:
        print("input is not an SVG, panicking", file=sys.stderr)
        exit(1)

    width = int(root.get("width", 0))
    height = int(root.get("height", 0))

    # z-order of random and option buttons depend on aspect ratio;
    # cutoff point is somewhere between 1229 (16:10) and 1366 (16:9)
    if args.screen_width < 1366:
        height = 88 if height <= 44 else 44

    root.set("height", str(height))
    root.set("viewBox", f"0 0 {width} {height}")

    tree.write(
        args.output,
        encoding="UTF-8",
        xml_declaration=True,
    )
