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
#ifndef DEFRINGE_H
#define DEFRINGE_H

#include <png.h>
#include <stdio.h>

extern char *argv0;

#define ERROR_INFO 0
#define ERROR_WARNING 1
#define ERROR_ERROR 2

void error(int priority, const char *format, ...)
    __attribute__((format(printf, 2, 3)));

#endif /* !DEFRINGE_H */