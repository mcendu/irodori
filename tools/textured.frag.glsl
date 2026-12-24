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

#version 460 core

layout(location = 0) in vec2 uv;

layout(location = 0) out vec4 color;

layout(set = 2, binding = 0) uniform sampler2D tex;

layout(set = 3, std140, binding = 0) uniform parameters {
    float opacity;
};

void main() {
  vec4 src = texture(tex, uv);
  color = vec4(src.rgb, 1.0) * vec4(src.a);
}
