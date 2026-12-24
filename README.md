irodori
=======
irodori is the codename for an unfinished skin for osu!(lazer) and
osu!(stable), inspired by Taiko no Tatsujin Nijiiro ver. and Osu!
Tatakae! Ouendan! The skin is designed for use with osu!(lazer),
without compromising too much on aesthetics and usability in stable.

This repository contains sources for the generic variant of irodori,
i.e. there is no anime characters or anything similar.

Prerequisites
-------------
The following tools are required:

  - GNU make
  - Inkscape (needs to be in PATH, not merely installed)
  - Info-ZIP zip
  - Python 3
  - C11 compiler (GCC or Clang recommended)
  - SDL3 and SDL3\_image, including development files
  - glslang
  - a working Vulkan driver

How to install a Vulkan driver depends on your hardware. Consult your
distribution, your computer manufacturer and/or your GPU vendor's
documentation for further info.

For the remaining required tools, on Debian, Ubuntu or other Debian
derivatives:

```console
# apt-get install \
    make zip inkscape python3 gcc libsdl3-dev libsdl3-image-dev \
    glslang-tools
```

On an RPM-based Linux distribution, like RHEL, Fedora, or Rocky:

```console
# dnf install \
    make zip inkscape python3 gcc SDL3-devel SDL3_image-devel glslang
```

On Windows, the tools can be installed in [MSYS2] using Pacman:

```console
$ pacman -S \
    zip \
    mingw-w64-ucrt-x86_64-make \
    mingw-w64-ucrt-x86_64-inkscape \
    mingw-w64-ucrt-x86_64-python \
    mingw-w64-ucrt-x86_64-gcc \
    mingw-w64-ucrt-x86_64-sdl3 \
    mingw-w64-ucrt-x86_64-sdl3-image \
    mingw-w64-ucrt-x86_64-glslang
```

[MSYS2]: https://www.msys2.org/

[Potta One][potta] is irodori's main theme font, available on Google
Fonts. You need to install it for the skin to build correctly.

[potta]: https://fonts.google.com/specimen/Potta+One

Compiling and installing
------------------------
To compile irodori:

```console
$ make
```

irodori is compiled for a 4:3 aspect ratio by default. To compile for
a different aspect ratio, use the WIDTH variable:

```console
$ make WIDTH=1366
```

Here is a list of common aspect ratios and their respective WIDTH
values:

| Aspect ratio | WIDTH |
|--------------|------:|
| 4:3          |  1024 |
| 3:2          |  1152 |
| 8:5 (16:10)  |  1229 |
| 16:9         |  1366 |
| 7:3 (21:9)   |  1792 |
| 43:18        |  1835 |
| 32:9         |  2731 |

To install irodori, open the generated OSK file whose filename starts
with `irodori`.

License
-------
Unless otherwise stated, images and other files in this repository are
available under the terms of [Creative Commons Attribution-ShareAlike
4.0 International][cc-by-sa]. This means you are free to:

  - Share &mdash; copy and redistribute the material in any medium or
    format for any purpose, even commercially.

  - Adapt &mdash; remix, transform, and build upon the material for
    any purpose, even commercially.

The licensor cannot revoke these freedoms as long as you follow the
license terms:

  - Attribution &mdash; You must give appropriate credit, provide a
    link to the license, and indicate if changes were made. You may
    do so in any reasonable manner, but not in a way that suggests
    the licensor endorsed you or your use.

  - ShareAlike &mdash; If you remix, transform, or build upon the
    material, you must distribute your contributions under the same
    license as the original.

  - No additional restrictions &mdash; You may not apply legal terms
    or technological measures that legally restrict others from doing
    anything the license permits.

[cc-by-sa]: https://creativecommons.org/licenses/by-sa/4.0/
