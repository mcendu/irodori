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

"""Generates a customized Taiko no Tatsujin style name plate."""

from __future__ import annotations
from argparse import ArgumentParser, FileType
from typing import TYPE_CHECKING
from xml.etree.ElementTree import Element
import copy
import os.path
import xml.etree.ElementTree as etree

etree.register_namespace("", "http://www.w3.org/2000/svg")


def generate_nameplate(
    svg: etree.ElementTree, title: str, title_lang: str, player: str, player_lang: str
):
    title_element = svg.find(".//*[@id='title']")
    player_element = svg.find(".//*[@id='player']")

    if title_element is not None and player_element is not None:
        title_element.text = title
        title_element.set("lang", title_lang)
        player_element.text = player
        player_element.set("lang", player_lang)
        return svg

    raise ValueError("input does not have the required SVG elements")


if __name__ == "__main__":
    argparse = ArgumentParser(
        description="Generates a customized Taiko no Tatsujin style name plate.",
        exit_on_error=True,
    )
    argparse.add_argument("--title", nargs="?", default="太鼓の初心者")
    argparse.add_argument("--title-lang", nargs="?", default="ja")
    argparse.add_argument("--player", nargs="?", default="Mocha")
    argparse.add_argument("--player-lang", nargs="?", default="en")
    argparse.add_argument("input", type=FileType('r', encoding='UTF-8'))
    argparse.add_argument("output")

    args = argparse.parse_args()

    tree = etree.parse(args.input)
    generate_nameplate(
        tree,
        title=args.title,
        title_lang=args.title_lang,
        player=args.player,
        player_lang=args.player_lang,
    )
    tree.write(
        args.output,
        encoding="UTF-8",
        xml_declaration=True,
    )
