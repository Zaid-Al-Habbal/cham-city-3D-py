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
