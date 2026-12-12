"""One-off converter: C++ ``Scene::Scene()`` -> Python area modules.

``Scene.cpp`` is a long, very regular script (matrix chains, generator calls, simple loops, no
branching), so it is converted mechanically instead of retyped. The output is plain Python that
keeps the C++ statement order and comments, split into one module per area of the mall. Review
the generated modules like hand-written code; the tests compare them with a dump of the original.

Usage::

    python tools/port_scene.py --cpp-root /path/to/cham-city-3D
"""

from __future__ import annotations

import argparse
import re
from pathlib import Path

from model_table import MODELS

# (module, first line (1-based), text that line must contain). Each area runs to the next start.
AREAS = [
    ("exterior", 9, "const glm::mat4 MODEL"),
    ("mall_floor", 159, "INSIDE THE MALL"),
    ("suite_shop", 169, "SUITE_SHOP"),
    ("shirt_shop", 529, "SHIRT_SHOP"),
    ("shoes_shop", 886, "SHOES_SHOP"),
    ("dress_shop", 1404, "GROUND FLOOR"),
    ("restaurant", 1819, "RESTAURANT"),
    ("furniture_store", 2434, "^^^^"),
    ("tech_store", 2985, "^^^^"),
    ("jewelry_store", 3834, "^^^^"),
    ("palms", 5712, "PALM"),
    ("elevator", 5803, "ELEVATOR START HERE"),
    ("escalators", 5947, "ESCALATOR"),
    ("outside", 6014, "ROAD"),
    ("billboards", 6176, "AD1"),
    ("vehicles", 6243, "CAR1"),
    ("logo", 6270, "The logo"),
]
SCENE_END = 6300  # last line of the constructor body (before its closing brace on 6301)

HEADER_NAMES = re.compile(r'\b([A-Z][A-Z0-9_]*)\s*=\s*"([^"]*)"')
FLOAT_SUFFIX = re.compile(r"(?<![A-Za-z_0-9.])(\d+\.\d*|\.\d+|\d+)f\b")
MODEL_FILE = {f"../resources/objects/{rel}": name for name, rel in MODELS.items()}

GENERATORS = {"Cubesphere": "cubesphere", "Cylinder": "cylinder", "Cone": "cone", "Torus": "torus"}
CONTAINERS = {"Cubesphere": "cubes", "Cylinder": "cylinders", "Cone": "cones", "Torus": "toruses"}
BUFFER_CALLS = {
    "cube": "cube_buffers",
    "cylinder": "cylinder_buffers",
    "cone": "cone_buffers",
    "torus": "torus_buffers",
    "square": "square_buffers",
    "threeDmodel": "model_buffers",
}


def expr(text: str, used: set[str]) -> str:
    """C++ arithmetic expression -> Python (drops float suffixes, maps true/false)."""
    text = FLOAT_SUFFIX.sub(r"\1", text.strip())
    text = re.sub(r"\btrue\b", "True", text)
    text = re.sub(r"\bfalse\b", "False", text)
    text = text.replace("glm::", "")
    return text


def collect_names(header: Path) -> dict[str, str]:
    names: dict[str, str] = {}
    for ident, value in HEADER_NAMES.findall(header.read_text()):
        names[ident] = value
    return names


def write_names(names: dict[str, str], out: Path) -> None:
    lines = ['"""Object, texture and shader names (generated from App.h by tools/port_scene.py)."""', ""]
    lines += [f'{ident} = "{value}"' for ident, value in names.items()]
    out.write_text("\n".join(lines) + "\n")


class Area:
    def __init__(self, name: str, names: dict[str, str]):
        self.name = name
        self.names = names
        self.out: list[str] = []
        self.used: set[str] = set()
        self.uses_frange = False
        self.stack: list[tuple[str, int]] = []  # ("for" | "block", index of the for header line)
        self.depth = 1  # inside def build()
        self.written: set[str] = set()
        self.needs_in: set[str] = set()  # variables read before this area assigns them
        self.writes: set[str] = set()

    def read(self, name: str) -> str:
        var = self._var(name)
        if var not in self.written:
            self.needs_in.add(var)
        return var

    def write(self, name: str) -> str:
        var = self._var(name)
        self.written.add(var)
        self.writes.add(var)
        return var

    def emit(self, text: str, comment: str = "") -> None:
        line = "    " * self.depth + text
        if comment:
            line += ("  " if text else "") + "# " + comment.strip()
        self.out.append(line.rstrip())

    def ident(self, token: str) -> str:
        if token in self.names:
            self.used.add(token)
        else:
            raise ValueError(f"{self.name}: unknown identifier {token!r}")
        return token

    def statement(self, code: str, comment: str, lineno: int) -> None:
        c = code.strip()
        e = lambda s: expr(s, self.used)  # noqa: E731

        if not c:
            if comment:
                self.emit("", comment)
            elif self.out and self.out[-1] != "":
                self.out.append("")
            return
        if c == "{":
            self.stack.append(("block", 0))
            return
        if c == "}":
            kind = self.stack.pop()
            if kind[0] == "for":
                self.depth -= 1
                header = kind[1]
                if not any(re.search(r"\bi\b", line) for line in self.out[header + 1 :]):
                    self.out[header] = self.out[header].replace("for i in", "for _ in", 1)
            return
        if m := re.fullmatch(r"for ?\(int i ?= ?(\d+); ?i ?(<|<=) ?(\d+); ?i\+\+\) ?\{?", c):
            lo, op, hi = int(m[1]), m[2], int(m[3])
            self.emit(f"for i in range({lo}, {hi + (op == '<=')}):", comment)
            self.stack.append(("for", len(self.out) - 1))
            self.depth += 1
            return
        if m := re.fullmatch(
            r"for ?\(float i ?= ?([\d.]+f?); ?i ?< ?([\d.]+f?); ?i ?\+= ?([\d.]+f?)\) ?\{?", c
        ):
            self.emit(f"for i in frange({e(m[1])}, {e(m[2])}, {e(m[3])}):", comment)
            self.uses_frange = True
            self.stack.append(("for", len(self.out) - 1))
            self.depth += 1
            return
        if c.startswith(("const glm::mat4 MODEL", "const glm::vec3 X", "mat4 appModel = MODEL;")):
            return  # constants and the initial identity live in the module preamble
        if m := re.fullmatch(r"(?:mat4? )?(appModel|curModel) ?= ?(MODEL|appModel|curModel);", c):
            rhs = "IDENTITY" if m[2] == "MODEL" else self.read(m[2])
            self.emit(f"{self.write(m[1])} = {rhs}", comment)
            return
        if m := re.fullmatch(
            r"(appModel|curModel) ?= ?(translate|scale)\((appModel|curModel), ?vec3\((.*)\)\);", c
        ):
            src = self.read(m[3])
            self.emit(f"{self.write(m[1])} = {m[2]}({src}, vec3({e(m[4])}))", comment)
            return
        if m := re.fullmatch(
            r"(appModel|curModel) ?= ?rotate\((appModel|curModel), ?radians\((.*)\), ?([XYZ])\);", c
        ):
            src = self.read(m[2])
            self.emit(f"{self.write(m[1])} = rotate({src}, radians({e(m[3])}), {m[4]})", comment)
            return
        if m := re.fullmatch(r"models\[(\w+)\]\.(?:PB|push_back)\((appModel|curModel)\);", c):
            self.emit(f"models[{self.ident(m[1])}].append({self.read(m[2])})", comment)
            return
        if m := re.fullmatch(r"models\[(\w+)\]\.resize\((\d+)\);", c):
            self.emit(f"scene.resize_instances({self.ident(m[1])}, {m[2]})", comment)
            return
        if m := re.fullmatch(r"(cubes|cylinders|cones|toruses)\[(\w+)\] ?= ?(\w+)\((.*)\);", c):
            kind = m[3]
            self.emit(f"{m[1]}[{self.ident(m[2])}] = {GENERATORS[kind]}({e(m[4])})", comment)
            return
        if m := re.fullmatch(r"cubes\[(\w+)\]\.reverseNormals\(\);", c):
            name = self.ident(m[1])
            self.emit(f"cubes[{name}] = cubes[{name}].reversed()", comment)
            return
        if m := re.fullmatch(r"(cube|cylinder|cone|torus|square|threeDmodel)Buffers\((\w+)\);", c):
            self.emit(f"scene.{BUFFER_CALLS[m[1]]}({self.ident(m[2])})", comment)
            return
        if m := re.fullmatch(r'threeDModels\[(\w+)\] ?= ?Model\("([^"]+)"\);', c):
            self.emit(f'scene.load_model({self.ident(m[1])}, "{MODEL_FILE[m[2]]}")', comment)
            return
        raise ValueError(f"{self.name}: cannot convert line {lineno}: {code!r}")

    @staticmethod
    def _var(name: str) -> str:
        return "m" if name == "appModel" else "cur"


def parse_area(name: str, lines: list[str], first_line: int, names: dict[str, str]) -> Area:
    area = Area(name, names)
    for offset, raw in enumerate(lines):
        text = raw.rstrip()
        stripped = text.strip()
        if stripped.startswith("//"):
            comment = stripped[2:]
            area.emit("", comment) if comment.strip() else area.statement("", "", first_line + offset)
            continue
        code, _, comment = text.partition("//")
        area.statement(code, comment, first_line + offset)
    assert not area.stack, f"{name}: unbalanced braces"
    while area.out and area.out[-1] == "":
        area.out.pop()
    return area


def render_area(area: Area, carry_in: set[str], carry_out: set[str]) -> str:
    """``carry_in``/``carry_out``: matrix variables ('m', 'cur') handed over between areas."""
    body: list[str] = []
    for line in area.out:  # collapse runs of blank lines
        if line == "" and body and body[-1] == "":
            continue
        body.append(line)
    text = "\n".join(body)

    def uses(token: str) -> bool:
        return re.search(rf"\b{token}\b", text) is not None

    glm_names = [n for n in ("radians", "rotate", "scale", "translate", "vec3") if uses(n)]
    generators = [n for n in ("cone", "cubesphere", "cylinder", "torus") if uses(n)]
    common = [n for n in ("IDENTITY", "X", "Y", "Z", "frange") if uses(n)]
    aliases = [n for n in ("cubes", "cylinders", "cones", "toruses", "models") if uses(n)]

    head = [
        f'"""Scene area: {area.name.replace("_", " ")} (converted from Scene.cpp by tools/port_scene.py)."""',
        "",
        "from __future__ import annotations",
        "",
    ]
    if glm_names:
        head += [f"from pyglm.glm import {', '.join(glm_names)}", ""]
    if generators:
        head += [f"from ..geometry import {', '.join(generators)}", ""]
    head += ["from .builder import SceneBuilder"]
    if common:
        head += [f"from .common import {', '.join(common)}"]
    if area.used:
        head += ["from .names import (", *[f"    {n}," for n in sorted(area.used)], ")"]
    head += ["", "", "def build(scene: SceneBuilder) -> None:"]
    if aliases:
        lhs = ", ".join(aliases)
        rhs = ", ".join(f"scene.{n}" for n in aliases)
        head.append(f"    {lhs} = {rhs}")
    vars_in = sorted(carry_in)
    if vars_in:
        head.append(f"    {', '.join(vars_in)} = {', '.join('scene.' + v for v in vars_in)}  # carried over")
    tail = []
    vars_out = sorted(carry_out)
    if vars_out:
        tail.append(
            f"    {', '.join('scene.' + v for v in vars_out)} = {', '.join(vars_out)}  # carried over"
        )
    return "\n".join(head + body + tail) + "\n"


def main() -> None:
    parser = argparse.ArgumentParser(
        description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter
    )
    parser.add_argument("--cpp-root", type=Path, required=True)
    parser.add_argument("--out", type=Path, default=Path("src/cham_city/scene"))
    args = parser.parse_args()

    names = collect_names(args.cpp_root / "includes/App/App.h")
    write_names(names, args.out / "names.py")
    src = (args.cpp_root / "src/App/Scene.cpp").read_text().splitlines()

    bounds = [a[1] for a in AREAS] + [SCENE_END + 1]
    areas: list[Area] = []
    for idx, (name, start, needle) in enumerate(AREAS):
        if needle not in src[start - 1]:
            raise SystemExit(f"{name}: line {start} is {src[start - 1]!r}, expected {needle!r}")
        end = bounds[idx + 1]
        areas.append(parse_area(name, src[start - 1 : end - 1], start, names))
        print(f"{name:16s} lines {start}-{end - 1}")
    # matrices that one area reads before writing must come from an earlier area
    for idx, area in enumerate(areas):
        carry_out = {v for later in areas[idx + 1 :] for v in later.needs_in if v in area.writes}
        # only the nearest later area that needs it matters, but handing over is harmless
        (args.out / f"{area.name}.py").write_text(render_area(area, area.needs_in, carry_out))
        if area.needs_in:
            print(f"  note: {area.name} continues from the previous area's {sorted(area.needs_in)}")
    order = ",\n".join(f'    "{a[0]}"' for a in AREAS)
    (args.out / "areas.py").write_text(
        '"""Build order of the scene areas (the C++ constructor ran them in this order)."""\n\n'
        f"AREAS = (\n{order},\n)\n"
    )


if __name__ == "__main__":
    main()
