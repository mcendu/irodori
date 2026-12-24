/*
 * Copyright (c) 2026 McEndu.
 *
 * This program is free software: you can redistribute it and/or modify
 * it under the terms of the GNU General Public License as published by
 * the Free Software Foundation, either version 3 of the License, or
 * (at your option) any later version.
 *
 * This program is distributed in the hope that it will be useful,
 * but WITHOUT ANY WARRANTY; without even the implied warranty of
 * MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
 * GNU General Public License for more details.
 *
 * You should have received a copy of the GNU General Public License
 * along with this program.  If not, see <https://www.gnu.org/licenses/>.
 */

#include "defringe.h"

#include <png.h>
#include <stdarg.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

char *argv0;

int main(int argc, char **argv) {
  argv0 = argv[0];

  if (argc != 3) {
    error(ERROR_ERROR, "program requires an input and output argument");
    exit(EXIT_FAILURE);
  }

  const char *inpath = argv[1];
  const char *outpath = argv[2];

  // open input
  png_image image;
  image.version = PNG_IMAGE_VERSION;
  image.opaque = NULL;
  image.warning_or_error = 0;

  // load image
  if (png_image_begin_read_from_file(&image, inpath) == 0) {
    error(ERROR_ERROR, "while reading %s: %s", inpath, image.message);
    png_image_free(&image);
    exit(EXIT_FAILURE);
  } else if (image.warning_or_error) {
    error(ERROR_WARNING, "while reading %s: %s", inpath, image.message);
  }
  image.warning_or_error = 0;

  image.format = PNG_FORMAT_RGBA;
  unsigned int width = image.width;
  unsigned int height = image.height;
  unsigned char(*data)[4] = malloc(PNG_IMAGE_SIZE(image));

  if (!data) {
    error(ERROR_ERROR, "cannot allocate image data buffer");
    png_image_free(&image);
    exit(EXIT_FAILURE);
  };

  if (png_image_finish_read(&image, NULL, data, 0, NULL) == 0) {
    error(ERROR_ERROR, "while reading %s: %s", inpath, image.message);
    png_image_free(&image);
    exit(EXIT_FAILURE);
  } else if (image.warning_or_error) {
    error(ERROR_WARNING, "while reading %s: %s", inpath, image.message);
  }
  image.warning_or_error = 0;

  // defringe; make transparent pixels black
  for (unsigned int i = 0; i < width * height; ++i) {
    if (data[i][3] == 0) {
      memset(data[i], 0, 3);
    }
  }

  // write
  if (png_image_write_to_file(&image, outpath, 0, data, 0, NULL) == 0) {
    error(ERROR_ERROR, "while writing to %s: %s", outpath, image.message);
    free(data);
    exit(EXIT_FAILURE);
  } else if (image.warning_or_error) {
    error(ERROR_WARNING, "while writing to %s: %s", outpath, image.message);
  }

  free(data);
  exit(EXIT_SUCCESS);
}

void error(int priority, const char *format, ...) {
  va_list ap;
  static const char *priority_text[] = {
      [ERROR_INFO] = "info",
      [ERROR_WARNING] = "warning",
      [ERROR_ERROR] = "error",
  };

  if (priority > ERROR_ERROR)
    priority = ERROR_ERROR;

  fprintf(stderr, "%s: %s: ", argv0, priority_text[priority]);
  va_start(ap, format);
  vfprintf(stderr, format, ap);
  va_end(ap);
  fputs("\n", stderr);
}