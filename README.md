# cham-city-3d-py

Python port of [Cham City 3D](https://github.com/Zaid-Al-Habbal/cham-city-3D) using ModernGL, pygame, PyGLM and Pillow.

```
uv sync
uv run pytest
uv run cham-city
```

Work in progress: see `CHANGES.md` for deliberate deviations from the C++ original.

## Controls

| Input | Action |
| --- | --- |
| W A S D, mouse | walk / look (Shift to run) |
| Left mouse button | day / night |
| Right mouse button | fly mode |
| Enter | drive the car (W/S drive, A/D steer) |
| 0 / 1 / 2 inside the lift | go to that floor |
| Esc | quit |

The mall door slides open when you stand in front of it, the escalators carry you, and the lift
doors close and open by themselves. Debug flags: `--no-audio`, `--night`, `--drive`, `--camera X Y Z [YAW PITCH]`,
`--frames N --screenshot out.png`.

## Assets

Textures, skybox faces and baked models live in `assets/` (Git LFS). To rebuild them from the
original C++ project instead:

```
uv run --group tools python tools/bake_models.py --source /path/to/cham-city-3D/resources/objects
python tools/collect_assets.py --cpp-root /path/to/cham-city-3D
```
