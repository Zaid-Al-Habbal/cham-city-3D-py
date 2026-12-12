"""Bake the original FBX / OBJ / glTF models to GLB with the C++ loader's Assimp settings.

The C++ project imported every model with::

    aiProcess_Triangulate | aiProcess_GenSmoothNormals | aiProcess_FlipUVs | aiProcess_CalcTangentSpace

visited the node tree depth first, and drew each mesh as it came, ignoring node transforms.
This script reproduces exactly that, so the Python port draws identical triangles.

Usage (needs the ``tools`` dependency group)::

    uv run --group tools python tools/bake_models.py --source /path/to/cham-city-3D/resources/objects
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

import assimp_py
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from model_table import MODELS  # noqa: E402

from cham_city.gfx.glb import BakedMesh, write_glb  # noqa: E402

FLAGS = (
    assimp_py.Process_Triangulate
    | assimp_py.Process_GenSmoothNormals
    | assimp_py.Process_FlipUVs
    | assimp_py.Process_CalcTangentSpace
)


def _visit(node, scene, out: list[BakedMesh]) -> None:
    """Depth first, a node's own meshes before its children (Model::processNode)."""
    for index in node.mesh_indices:
        mesh = scene.meshes[index]
        n = mesh.num_vertices
        positions = np.asarray(mesh.vertices, dtype=np.float32).reshape(n, 3)
        normals = np.asarray(mesh.normals, dtype=np.float32).reshape(n, 3)
        if mesh.texcoords:
            texcoords = np.asarray(mesh.texcoords[0], dtype=np.float32).reshape(n, mesh.num_uv_components[0])[
                :, :2
            ]
        else:
            texcoords = np.zeros((n, 2), dtype=np.float32)  # same fallback as the C++
        out.append(
            BakedMesh(
                name=mesh.name or f"mesh{index}",
                positions=positions,
                normals=normals,
                texcoords=np.ascontiguousarray(texcoords),
                indices=np.asarray(mesh.indices, dtype=np.uint32),
                material_index=mesh.material_index,
            )
        )
    for child in node.children:
        _visit(child, scene, out)


def bake(source: Path, target: Path) -> int:
    scene = assimp_py.import_file(str(source), FLAGS)
    meshes: list[BakedMesh] = []
    _visit(scene.root_node, scene, meshes)
    write_glb(target, meshes)
    return len(meshes)


def main() -> int:
    parser = argparse.ArgumentParser(
        description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter
    )
    parser.add_argument("--source", type=Path, required=True, help="resources/objects of the C++ project")
    parser.add_argument("--out", type=Path, default=Path("assets/models"))
    parser.add_argument("--only", nargs="*", help="bake just these output names")
    args = parser.parse_args()
    args.out.mkdir(parents=True, exist_ok=True)
    failed = 0
    for name, rel in MODELS.items():
        if args.only and name not in args.only:
            continue
        src = args.source / rel
        if not src.exists():
            print(f"MISSING {name}: {src}")
            failed += 1
            continue
        try:
            count = bake(src, args.out / f"{name}.glb")
        except Exception as exc:  # noqa: BLE001
            print(f"FAILED  {name}: {exc}")
            failed += 1
            continue
        print(f"ok      {name}: {count} mesh(es)")
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
