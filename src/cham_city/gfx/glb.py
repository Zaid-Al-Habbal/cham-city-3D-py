"""Minimal GLB (binary glTF 2.0) writer and reader for baked geometry.

The baked models carry geometry only: for every mesh a position (VEC3), normal (VEC3),
texcoord (VEC2) accessor and a uint32 index accessor. Each mesh is one node, in the order
the C++ ``Model::processNode`` visited them, and node transforms are left at identity
because the C++ loader ignored them as well.
"""

from __future__ import annotations

import json
import struct
from dataclasses import dataclass
from pathlib import Path

import numpy as np

from ..geometry.data import Geometry

_MAGIC = 0x46546C67  # "glTF"
_JSON_CHUNK = 0x4E4F534A
_BIN_CHUNK = 0x004E4942
_FLOAT, _UINT = 5126, 5125
_ARRAY_BUFFER, _ELEMENT_ARRAY_BUFFER = 34962, 34963


@dataclass(frozen=True)
class BakedMesh:
    name: str
    positions: np.ndarray  # (N, 3) float32
    normals: np.ndarray  # (N, 3) float32
    texcoords: np.ndarray  # (N, 2) float32
    indices: np.ndarray  # (M,) uint32
    material_index: int = 0

    def geometry(self) -> Geometry:
        verts = np.concatenate([self.positions, self.normals, self.texcoords], axis=1).astype(np.float32)
        return Geometry(np.ascontiguousarray(verts), self.indices.astype(np.uint32))


def _pad(data: bytes, fill: bytes) -> bytes:
    return data + fill * (-len(data) % 4)


def write_glb(path: str | Path, meshes: list[BakedMesh]) -> None:
    blob = bytearray()
    views: list[dict] = []
    accessors: list[dict] = []

    def add(array: np.ndarray, component: int, kind: str, target: int, bounds: bool = False) -> int:
        data = np.ascontiguousarray(array).tobytes()
        views.append({"buffer": 0, "byteOffset": len(blob), "byteLength": len(data), "target": target})
        blob.extend(_pad(data, b"\0"))
        acc = {
            "bufferView": len(views) - 1,
            "componentType": component,
            "count": int(array.shape[0]),
            "type": kind,
        }
        if bounds:
            acc["min"] = array.min(axis=0).astype(float).tolist()
            acc["max"] = array.max(axis=0).astype(float).tolist()
        accessors.append(acc)
        return len(accessors) - 1

    gltf_meshes, nodes = [], []
    for mesh in meshes:
        attrs = {
            "POSITION": add(mesh.positions.astype(np.float32), _FLOAT, "VEC3", _ARRAY_BUFFER, bounds=True),
            "NORMAL": add(mesh.normals.astype(np.float32), _FLOAT, "VEC3", _ARRAY_BUFFER),
            "TEXCOORD_0": add(mesh.texcoords.astype(np.float32), _FLOAT, "VEC2", _ARRAY_BUFFER),
        }
        idx = add(mesh.indices.astype(np.uint32), _UINT, "SCALAR", _ELEMENT_ARRAY_BUFFER)
        gltf_meshes.append(
            {
                "name": mesh.name,
                "primitives": [{"attributes": attrs, "indices": idx, "mode": 4}],
                "extras": {"material_index": mesh.material_index},
            }
        )
        nodes.append({"name": mesh.name, "mesh": len(gltf_meshes) - 1})

    doc = {
        "asset": {"version": "2.0", "generator": "cham-city bake_models"},
        "scene": 0,
        "scenes": [{"nodes": list(range(len(nodes)))}],
        "nodes": nodes,
        "meshes": gltf_meshes,
        "accessors": accessors,
        "bufferViews": views,
        "buffers": [{"byteLength": len(blob)}],
    }
    json_bytes = _pad(json.dumps(doc, separators=(",", ":")).encode(), b" ")
    total = 12 + 8 + len(json_bytes) + 8 + len(blob)
    out = struct.pack("<III", _MAGIC, 2, total)
    out += struct.pack("<II", len(json_bytes), _JSON_CHUNK) + json_bytes
    out += struct.pack("<II", len(blob), _BIN_CHUNK) + bytes(blob)
    Path(path).write_bytes(out)


def read_glb(path: str | Path) -> list[BakedMesh]:
    data = Path(path).read_bytes()
    magic, version, length = struct.unpack_from("<III", data, 0)
    if magic != _MAGIC or version != 2 or length != len(data):
        raise ValueError(f"{path}: not a valid GLB 2.0 file")
    doc: dict = {}
    blob = b""
    offset = 12
    while offset < len(data):
        size, kind = struct.unpack_from("<II", data, offset)
        chunk = data[offset + 8 : offset + 8 + size]
        if kind == _JSON_CHUNK:
            doc = json.loads(chunk)
        elif kind == _BIN_CHUNK:
            blob = chunk
        offset += 8 + size

    def accessor(i: int) -> np.ndarray:
        acc = doc["accessors"][i]
        view = doc["bufferViews"][acc["bufferView"]]
        dtype = np.uint32 if acc["componentType"] == _UINT else np.float32
        width = {"SCALAR": 1, "VEC2": 2, "VEC3": 3}[acc["type"]]
        flat = np.frombuffer(blob, dtype=dtype, count=acc["count"] * width, offset=view["byteOffset"])
        return flat.reshape(acc["count"], width) if width > 1 else flat

    meshes = []
    for node in doc["nodes"]:  # node order is the draw order
        mesh = doc["meshes"][node["mesh"]]
        prim = mesh["primitives"][0]
        attrs = prim["attributes"]
        meshes.append(
            BakedMesh(
                name=mesh.get("name", ""),
                positions=accessor(attrs["POSITION"]),
                normals=accessor(attrs["NORMAL"]),
                texcoords=accessor(attrs["TEXCOORD_0"]),
                indices=accessor(prim["indices"]),
                material_index=mesh.get("extras", {}).get("material_index", 0),
            )
        )
    return meshes
