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
Generate a selection-mode for a specific aspect ratio.

Aspect ratio is specified as pixels per row under 768p, e.g. 1024 means
4:3 and 1366 roughly means 16:9.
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

    if args.screen_width > 1024:
        # widescreen
        overlay_width = args.screen_width - 224
    else:
        # standard
        overlay_width = args.screen_width - 192

    height = int(root.get("height", "0"))
    root.set("width", str(overlay_width))
    root.set("viewBox", f"0 0 {overlay_width} {height}")

    # move overlays
    overlays = tree.find(".//*[@id='overlays']")

    if overlays is None:
        print("cannot find #overlays", file=sys.stderr)
    else:
        overlays.set("transform", f"translate({overlay_width})")

    # antifringe rectangle is used in sd and invisible in hd
    antifringe = tree.find(".//*[@id='antifringe']")

    if antifringe is None:
        print("cannot find #antifringe", file=sys.stderr)
    elif args.screen_width > 1024:
        antifringe.set("style", "display:none")

    # z-order of random and option buttons depend on aspect ratio;
    # cutoff point is between 1152 (3:2) and 1229 (16:10).
    # the appearance of 5th tab is also around the cutoff point.
    random = tree.find(".//*[@id='random']")
    options = tree.find(".//*[@id='options']")

    if random is None or options is None:
        print("cannot find #random or #options", file=sys.stderr)
    elif args.screen_width < 1229:
        random.set("transform", "translate(0,44)")
        options.set("transform", "translate(0, -44)")

    cover_wide = tree.find(".//*[@id='cover-wide']")
    cover_standard = tree.find(".//*[@id='cover-standard']")

    if cover_wide is None or cover_standard is None:
        print("cannot find #cover-wide or #cover-standard", file=sys.stderr)
    elif args.screen_width < 1229:
        cover_wide.set("style", "display:none")
    else:
        cover_standard.set("style", "display:none")

    tree.write(
        args.output,
        encoding="UTF-8",
        xml_declaration=True,
    )
