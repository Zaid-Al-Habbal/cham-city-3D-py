# Deviations from the C++ original

Each entry records a deliberate difference and why.

- Geometry generators are ported 1:1 (vertex and index order included) and verified against golden data
  dumped from the original C++ sources.
- Scene construction (`Scene::Scene()`) is converted mechanically by `tools/port_scene.py` into
  one module per area under `src/cham_city/scene/`. `tests/test_scene.py` compares all 3,781 instance
  matrices, the 121 draw buffers and the 43 model uploads with a dump of the real C++ constructor.
- The C++ `VBO(std::vector<float>, int)` uploads `size * sizeof(mat4)` bytes from a much smaller
  vector (reads past the end of the array). The port uploads exactly the vertex data.
- `std::vector<mat4>::resize` padding slots (escalators, elevator, door) are zero matrices; the
  animation code fills them before they are drawn.
- Textures: the C++ declares a pixel format per file that sometimes disagrees with the file (24 cases:
  greyscale maps uploaded as RGB, an RGB PNG as RGBA, palette PNGs). Those uploads were misread. Pillow
  converts every image to RGBA, so they now load correctly (`tools/port_textures.py` lists them).
- Camera: near/far planes 2 and 30000 and the 45 degree zoom are the originals. The aspect ratio follows
  the window instead of the fixed 800x600.
- Draw calls for names the C++ never filled in (`SCREEN2`, `CAR3`, `CAR1_TEX3`, `CAR3_SPEC`) draw nothing
  there (empty VAO and unordered_map defaults); here they are skipped explicitly.
- The specular map is never actually bound in the original (the sampler uniform names do not exist in
  the shaders), so both samplers read texture unit 0. That is reproduced; `--correct-specular` binds
  the specular maps on unit 1 instead.
- The window opens with 4x MSAA and vsync, and falls back to fewer features when the driver has none.
- Right mouse button toggles fly mode and left mouse button toggles night, as in the original.
- Animations are time-based. The original advances every animation by a fixed step per rendered frame
  (it assumes 60 fps); here each step is scaled by the real frame time (`MovingParts.begin_frame`), so the
  mall door (1.5 s), escalator belts (0.92 s per step wrap), escalator rides (6.7 s), elevator doors (1.5 s)
  and elevator trips (7.1 s per floor) take the same time at any frame rate. `tests/test_moving.py` compares
  every pose with a frame-by-frame transcription of the C++ at 60 fps, and at 30, 75, 120 and 144 fps.
  A frame longer than 0.1 s (loading, dragging the window) is clamped so nothing teleports.
- Car steering: the original turned the heading at `radians(1700 * dt)` degrees per second (29.67) and the
  model at 30 degrees per second, because it converted to radians twice. Both now use one rate, 30 degrees
  per second (`CAR_TURN_RATE`). Speed (4800 units/s) is unchanged.
- Elevator trip counters (`cnt0to1` ... `cntEleDoor`) moved from the controller into `MovingParts`; the
  controller only reports which floor button is held while inside the cabin.
