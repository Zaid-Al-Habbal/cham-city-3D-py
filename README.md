# cham-city-3d-py

Python port of [Cham City 3D](https://github.com/Zaid-Al-Habbal/cham-city-3D) using ModernGL, pygame, PyGLM and Pillow.

```
uv sync
uv run pytest
uv run cham-city
```

Work in progress: see `CHANGES.md` for deliberate deviations from the C++ original.

## Assets

Textures, skybox faces and baked models live in `assets/` (Git LFS). To rebuild them from the
original C++ project instead:

```
uv run --group tools python tools/bake_models.py --source /path/to/cham-city-3D/resources/objects
python tools/collect_assets.py --cpp-root /path/to/cham-city-3D
```
