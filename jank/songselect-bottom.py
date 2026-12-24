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
Generate a songselect-bottom for a specific aspect ratio.

Aspect ratio is specified as pixels per row under 768p, e.g. 1024 means
4:3 and 1366 roughly means 16:9.
"""

from argparse import ArgumentParser
from xml.etree.ElementTree import Element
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

    # adjust page size
    width = int(root.get("width", "0"))
    height = int(root.get("height", "0"))
    root.set("width", str(args.screen_width))
    root.set("viewBox", f"0 0 {args.screen_width} {height}")

    # adjust background width
    outline = tree.find(".//*[@id='bg-outline']")
    bg = tree.find(".//*[@id='bg']")

    if outline is None or bg is None:
        print("cannot find #bg or #bg-outline", file=sys.stderr)
        exit(1)

    outline.set("width", str(args.screen_width))
    bg.set("width", str(args.screen_width))

    # also adjust profile box for widescreen
    if args.screen_width > 1024:
        frame = tree.find(".//*[@id='profile-frame']")
        profile = tree.find(".//*[@id='profile']")
        label = tree.find(".//*[@id='profile-label']")

        if frame is None or profile is None or label is None:
            print(
                "cannot find #profile, #profile-frame or #profile-label",
                file=sys.stderr,
            )
            exit(1)

        frame.set("x", str(int(frame.get("x", 0)) + 32))
        profile.set("x", str(int(profile.get("x", 0)) + 32))
        label.set("x", str(int(label.get("x", 0)) + 32))

    tree.write(
        args.output,
        encoding="UTF-8",
        xml_declaration=True,
    )
