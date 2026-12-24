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

layout(location = 0) in vec4 a_pos;
layout(location = 1) in vec2 a_uv;

layout(location = 2) in mat3 i_colorGradientMatrix;
layout(location = 5) in mat3 i_alphaGradientMatrix;
layout(location = 8) in float i_timeScale;
layout(location = 9) in float i_zOffset;
layout(location = 10) in vec2 i_uvOffset;

layout(location = 0) out vec2 v_uv;
layout(location = 1) out float v_time;
layout(location = 2) out mat3 v_colorGradientMatrix;
layout(location = 5) out mat3 v_alphaGradientMatrix;

layout(set = 1, std140, binding = 0) uniform uniforms {
    mat4 projection;
    mat4 transform;
    float time;
};

void main() {
  vec4 pos = a_pos + vec4(0.0f, 0.0f, i_zOffset, 0.0f);
  gl_Position = projection * transform * pos;
  v_uv = a_uv + i_uvOffset;
  v_time = clamp(time * i_timeScale, 0.0f, 127.0f / 128.0f);
  v_colorGradientMatrix = i_colorGradientMatrix;
  v_alphaGradientMatrix = i_alphaGradientMatrix;
}
