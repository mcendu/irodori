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
layout(location = 1) in float time;
layout(location = 2) in mat3 colorGradientMatrix;
layout(location = 5) in mat3 alphaGradientMatrix;

layout(location = 0) out vec4 color;

layout(set = 2, binding = 0) uniform sampler2D tex;

void main() {
  vec4 base = texture(tex, uv);
  float baseAlpha = base.r;

  vec3 basePos = { base.g, time, 1.0 };
  vec3 colorPos = colorGradientMatrix * basePos;
  vec3 alphaPos = alphaGradientMatrix * basePos;

  float alpha = baseAlpha * texture(tex, alphaPos.xy / alphaPos.z).r;
  color = vec4(texture(tex, colorPos.xy / colorPos.z).rgb, 1.0) * vec4(alpha);
}
