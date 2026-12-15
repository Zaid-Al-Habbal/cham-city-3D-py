"""One-off converter: the draw sequence of ``Renderer::render()`` -> Python.

``render()`` is a long straight-line script: texture binds, ``draw`` calls, uniform sets and light
tweaks. The regular statements are converted mechanically; the few blocks with real logic (day and
night lights, escalators, the mall door, skybox, cubemap switch) are replaced by calls to hand-written
methods (see ``REPLACEMENTS``). Unknown statements stop the conversion, so nothing is dropped.

Usage::

    python tools/port_render.py --cpp-root /path/to/cham-city-3D
"""

from __future__ import annotations

import argparse
import re
from pathlib import Path

# (name, first line, last line) of each generated function, 1-based, inclusive.
SECTIONS = [
    ("draw_outside", 136, 233, "REF shader: the city outside the mall"),
    ("draw_mall", 255, 848, "MAIN shader: shops, furniture, lifts and escalators"),
    ("draw_alpha", 857, 990, "Transparent objects, drawn after the skybox"),
]

# first line -> (number of C++ lines replaced, replacement Python lines)
REPLACEMENTS: dict[int, tuple[int, list[str]]] = {
    # Escalator belt counter, hooks implemented with the moving parts (milestone 5).
    826: (1, ["r.moving.handle_elevator(c, cam_y)"]),
    835: (1, ["r.moving.tick_escalator()"]),
    837: (1, ["r.moving.turn_esc_on()"]),
    840: (2, ["r.moving.escalator_down(c, cam_x, cam_y, cam_z)"]),
    842: (1, ["r.moving.turn_esc2_on()"]),
    844: (2, ["r.moving.escalator_up(c, cam_x, cam_y, cam_z)"]),
    871: (16, ["r.moving.mall_door(cam_x, cam_y, cam_z)"]),
    920: (3, ["r.bind_mall_cubemap(ref)"]),
}

FLOAT_SUFFIX = re.compile(r"(?<![A-Za-z_0-9.])(\d+\.\d*|\.\d+|\d+)f\b")
LIGHT_FIELDS = {
    "numOfPoints": "num_points",
    "pointLightPosition": "point_position",
    "pointLightColor": "point_color",
    "pointLightLinear": "point_linear",
    "pointLightQuadratic": "point_quadratic",
    "pointLightSpecular": "point_specular",
    "pointLightConstant": "point_constant",
    "dirLightColor": "dir_light_color",
}
SHADERS = {"REF": "ref", "MAIN": "main", "SKYBOX": "skybox_shader"}


def expr(text: str) -> str:
    text = FLOAT_SUFFIX.sub(r"\1", text.strip())
    text = text.replace("glm::", "").replace("Color::", "Color.")
    text = re.sub(r"\bcos\(\(float\)glfwGetTime\(\)\)", "cos(r.time)", text)
    text = re.sub(r"mainLight\.numOfPoints", "main_light.num_points", text)
    text = re.sub(r"refLight\.numOfPoints", "ref_light.num_points", text)
    return text


class Converter:
    def __init__(self, names: set[str]):
        self.names = names
        self.out: list[str] = []
        self.depth = 1
        self.stack: list[str] = []
        self.used: set[str] = set()
        self.colors: set[str] = set()

    def name(self, token: str) -> str:
        if token not in self.names:
            raise ValueError(f"unknown name {token!r}")
        self.used.add(token)
        return token

    def emit(self, text: str, comment: str = "") -> None:
        line = "    " * self.depth + text
        if comment.strip():
            line += ("  " if text else "") + "# " + comment.strip()
        self.out.append(line.rstrip())

    def light(self, which: str) -> str:
        return "main_light" if which == "mainLight" else "ref_light"

    def statement(self, code: str, comment: str, lineno: int) -> None:  # noqa: C901 - flat dispatch table
        c = code.strip()
        if not c:
            if comment.strip():
                self.emit("", comment)
            elif self.out and self.out[-1] != "":
                self.out.append("")
            return
        if m := re.fullmatch(
            r"for ?\(int i ?= ?(\d+); ?i ?< ?(\d+|(?:main|ref)Light\.numOfPoints); ?i\+\+\) ?\{?", c
        ):
            self.emit(f"for i in range({m[1]}, {expr(m[2])}):", comment)
            self.stack.append("for")
            self.depth += 1
            return
        if re.fullmatch(r"shaders\[\w+\]\.use\(\);", c):
            return  # ModernGL writes uniforms without binding the program first
        if c == "}":
            self.stack.pop()
            self.depth -= 1
            return
        if m := re.fullmatch(
            r"TextureManager::enable\(shaders\[(\w+)\], ?textures\[(\w+)\], ?textures\[(\w+)\], ?([\d.]+f?)\);",
            c,
        ):
            self.emit(f"enable({SHADERS[m[1]]}, {self.name(m[2])}, {self.name(m[3])}, {expr(m[4])})", comment)
            return
        if m := re.fullmatch(
            r"draw\((\w+), ?(cubes|cylinders|toruses|cones)\[(\w+)\]\.getIndexCount\(\), ?(\d+)\);", c
        ):
            self.emit(f"draw({self.name(m[1])}, {m[2]}[{self.name(m[3])}].index_count, {m[4]})", comment)
            return
        if m := re.fullmatch(r"draw\((\w+), ?(\d+), ?(\d+)\);", c):
            self.emit(f"draw({self.name(m[1])}, {m[2]}, {m[3]})", comment)
            return
        if m := re.fullmatch(r"draw3Dmodel\((\w+)\);", c):
            self.emit(f"draw_model({self.name(m[1])})", comment)
            return
        if m := re.fullmatch(
            r"draw3Dmodel\((\w+), ?(\d+), ?(\d+|threeDModels\[\w+\]\.meshes\.size\(\))\);", c
        ):
            end = "None" if "meshes.size" in m[3] else m[3]
            self.emit(f"draw_model({self.name(m[1])}, {m[2]}, {end})", comment)
            return
        if m := re.fullmatch(r'shaders\[(\w+)\]\.set(Float|Int|Bool)\("(\w+)", ?(.*)\);', c):
            self.emit(f'{SHADERS[m[1]]}.set("{m[3]}", {expr(m[4])})', comment)
            return
        if m := re.fullmatch(r"(main|ref)Light\.(turnOnPoint|turnOnDir)\(\);", c):
            fn = "turn_on_point" if m[2] == "turnOnPoint" else "turn_on_dir"
            self.emit(f"{self.light(m[1] + 'Light')}.{fn}()", comment)
            return
        if m := re.fullmatch(r"((?:(?:main|ref)Light\.\w+(?:\[\w+\])? ?= ?)+)(.+);", c):
            targets = re.findall(r"(main|ref)Light\.(\w+)(\[\w+\])?", m[1])
            lhs = " = ".join(f"{self.light(w + 'Light')}.{LIGHT_FIELDS[f]}{idx}" for w, f, idx in targets)
            value = expr(m[2])
            self.colors.update(re.findall(r"Color\.(\w+)", value))
            self.emit(f"{lhs} = {value}", comment)
            return
        raise ValueError(f"line {lineno}: cannot convert {code!r}")


def convert(lines: list[str], first: int, last: int, names: set[str]) -> tuple[list[str], set[str], set[str]]:
    conv = Converter(names)
    lineno = first
    while lineno <= last:
        if lineno in REPLACEMENTS:
            span, repl = REPLACEMENTS[lineno]
            for line in repl:
                conv.emit(line)
            lineno += span
            continue
        text = lines[lineno - 1].rstrip()
        stripped = text.strip()
        if stripped.startswith("//"):
            conv.statement("", stripped[2:], lineno)
        elif stripped.startswith(("/*", "#if", "#endif")):
            pass
        else:
            code, _, comment = text.partition("//")
            conv.statement(code, comment, lineno)
        lineno += 1
    assert not conv.stack, "unbalanced braces"
    while conv.out and conv.out[-1] == "":
        conv.out.pop()
    body: list[str] = []
    for line in conv.out:
        if line == "" and body and body[-1] == "":
            continue
        body.append(line)
    return body, conv.used, conv.colors


def main() -> None:
    parser = argparse.ArgumentParser(
        description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter
    )
    parser.add_argument("--cpp-root", type=Path, required=True)
    parser.add_argument("--out", type=Path, default=Path("src/cham_city/render/world.py"))
    args = parser.parse_args()

    lines = (args.cpp_root / "src/App/Renderer.cpp").read_text().splitlines()
    names = set(re.findall(r"^([A-Z][A-Z0-9_]*) = ", Path("src/cham_city/scene/names.py").read_text(), re.M))
    functions: list[list[str]] = []
    used: set[str] = set()
    colors: set[str] = set()
    for name, first, last, doc in SECTIONS:
        body, u, col = convert(lines, first, last, names)
        used |= u
        colors |= col
        text = "\n".join(body)
        alias_table = {
            "ref": "r.ref",
            "main": "r.main",
            "ref_light": "r.ref_light",
            "main_light": "r.main_light",
            "enable": "r.enable",
            "draw": "r.draw",
            "draw_model": "r.draw_model",
            "cubes": "r.scene.cubes",
            "cylinders": "r.scene.cylinders",
            "toruses": "r.scene.toruses",
            "cones": "r.scene.cones",
            "cam_x": "r.camera.position.x",
            "cam_y": "r.camera.position.y",
            "cam_z": "r.camera.position.z",
        }
        aliases = [f"{k} = {v}" for k, v in alias_table.items() if re.search(rf"(?<![\w.]){k}\b", text)]
        functions.append(
            [
                f"def {name}(r: Renderer, c: Controller) -> None:",
                f'    """{doc}."""',
                *["    " + a for a in aliases],
                *body,
            ]
        )
    header = [
        '"""Per-frame draw sequence (converted from Renderer::render() by tools/port_render.py)."""',
        "",
        "from __future__ import annotations",
        "",
        "from typing import TYPE_CHECKING",
        "",
        "from math import cos",
        "",
        "from pyglm.glm import vec3",
        "",
        "from ..scene.names import (",
        *[f"    {n}," for n in sorted(used)],
        ")",
        "from .colors import Color",
        "",
        "if TYPE_CHECKING:",
        "    from ..controller import Controller",
        "    from .renderer import Renderer",
        "",
    ]
    text = "\n".join(header) + "\n\n" + "\n\n\n".join("\n".join(f) for f in functions) + "\n"
    args.out.write_text(text)
    print(f"wrote {args.out}: {len(functions)} functions, {len(used)} names, colours {sorted(colors)}")


if __name__ == "__main__":
    main()
