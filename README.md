# cham-city-3d-py

Python port of [Cham City 3D](https://github.com/Zaid-Al-Habbal/cham-city-3D), a walkable OpenGL model of a
shopping mall and its surroundings. Built with ModernGL, pygame (pygame-ce), PyGLM and Pillow. Runs on
Linux and Windows with an OpenGL 3.3 core profile.

![outside](docs/outside.png)

## Run

Python 3.13 and [uv](https://docs.astral.sh/uv/) are required.

```
git clone https://github.com/Zaid-Al-Habbal/cham-city-3d-py
cd cham-city-3d-py
uv sync
uv run cham-city
```

The textures, baked models and audio (about 270 MB) are ordinary files in `assets/`, so a clone is
enough. If you install the package elsewhere, point `CHAM_CITY_ASSETS` at that folder.

## Controls

| Input | Action |
| --- | --- |
| W A S D, mouse | walk / look (Shift to run, wheel to zoom) |
| Left mouse button | day / night |
| Right mouse button | fly mode |
| Enter | drive the car (W/S drive, A/D steer) |
| 0 / 1 / 2 inside the lift | go to that floor |
| Esc | quit |

The mall door slides open when you stand in front of it, escalators carry you, and the lift doors
close and open by themselves. Sound sources (shop music, mall and street ambience) are positioned in
the world and fade and pan as you move.

Options: `--no-audio`, `--night`, `--drive`, `--camera X Y Z [YAW PITCH]`, `--correct-specular`,
`--frames N --screenshot out.png` (renders N frames, saves the last one, and exits).

## How it is organised

| Path | Contents |
| --- | --- |
| `src/cham_city/geometry/` | cube-sphere, cylinder, cone and torus generators, ported 1:1 |
| `src/cham_city/gfx/` | ModernGL wrappers: shaders, textures, instanced meshes, GLB models, skybox, lights |
| `src/cham_city/scene/` | `Scene.cpp` converted to one module per area (shops, restaurant, lift, ...) |
| `src/cham_city/render/` | per-frame draw sequence, texture table, moving parts (door, escalators, lift, car) |
| `src/cham_city/audio/` | pygame.mixer engine and the 19 positioned sound sources |
| `src/cham_city/shaders/` | the original GLSL 330 shaders |
| `tools/` | one-off converters and the asset pipeline (not needed to run the game) |
| `tests/` | see below |

`CHANGES.md` lists every deliberate difference from the C++ original (and the original's bugs that
were kept or fixed).

## Tests

```
uv run pytest
```

* geometry generators against 83 golden cases dumped from the C++ code;
* the whole scene (3,781 instance matrices, 121 draw buffers, 43 model uploads) against a dump of the
  real `Scene::Scene()`;
* moving parts against a frame-by-frame transcription of the C++ at 60 fps, and at other frame rates;
* headless ModernGL tests (shaders, meshes, a full frame), skipped when the machine has no OpenGL 3.3
  context.

On a machine without a sound card set `SDL_AUDIODRIVER=dummy`.

The CPU cost of a frame is about 5 ms of Python (around 220 draw calls); the rest is the GPU.

## Rebuilding the assets from the C++ project

Only needed if you want to regenerate `assets/`:

```
uv run --group tools python tools/bake_models.py --source /path/to/cham-city-3D/resources/objects
python tools/collect_assets.py --cpp-root /path/to/cham-city-3D
```

`bake_models.py` runs the original FBX / OBJ / glTF files through Assimp with the same flags as the C++
loader and stores the geometry as GLB. `port_scene.py`, `port_render.py`, `port_textures.py` and
`port_audio.py` are the converters that produced the scene, draw sequence, texture table and sound
table from the C++ sources.

## Credits and license

The code is MIT licensed, like the original. The models, textures and music in `assets/` are the ones
shipped with the original project and keep their own licenses: the tracks are NoCopyrightSounds
releases and other free-to-use music, and the 3D models come from public model libraries. Check the
terms before redistributing them.
