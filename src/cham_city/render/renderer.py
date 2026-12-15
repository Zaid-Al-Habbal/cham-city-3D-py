"""Frame rendering (port of ``Renderer.cpp``): lights, passes and draw helpers."""

from __future__ import annotations

import time

import moderngl
from pyglm import glm
from pyglm.glm import vec3

from .. import config
from ..controller import Controller
from ..gfx.light import Light
from ..gfx.shader import Shader
from ..gfx.skybox import Skybox
from ..gfx.texture import load_cubemap
from ..scene import SceneBuilder
from ..scene.names import MALL_DOOR  # noqa: F401  (used by the moving parts)
from . import world
from .colors import Color
from .moving import MovingParts
from .resources import load_mall_cubemap, load_shaders, load_textures, upload_scene
from .texture_table import TEXTURES

ENV_UNIT = 2  # texture unit of the environment cubemap in the reflection shaders


class Renderer:
    def __init__(self, ctx: moderngl.Context, scene: SceneBuilder, *, correct_specular: bool = False):
        self.ctx = ctx
        self.scene = scene
        self.correct_specular = correct_specular
        shaders = load_shaders(ctx)
        self.ref, self.main, self.skybox_shader = shaders["ref"], shaders["main"], shaders["skybox"]
        self.textures = load_textures(ctx)
        self.meshes, self.models = upload_scene(ctx, scene)
        self.skybox = Skybox(
            ctx,
            self.skybox_shader,
            _skybox_cubemap(ctx, "morning2"),
            _skybox_cubemap(ctx, "night2"),
        )
        self.mall_cubemap = load_mall_cubemap(ctx)
        self.main_light = Light(self.main, False, 1, False)
        self.ref_light = Light(self.ref, True, 0, False)
        self.moving = MovingParts(self)
        self.camera = None  # set every frame
        self.time = 0.0
        self.aspect = config.WINDOW_SIZE[0] / config.WINDOW_SIZE[1]
        self._active_program: moderngl.Program = self.ref.program
        self._missing: set[str] = set()
        self.cnt_mall_door = 90
        self.cnt_esc = 55
        self.cnt_going_down_using_esc = self.cnt_going_up_using_esc = 0

    # --- state helpers used by the generated draw sequence -------------------------------
    def enable(self, shader: Shader, diffuse: str, specular: str, texture_cnt: float) -> None:
        """``TextureManager::enable``: bind both textures to the units they were created for.

        The C++ sets the sampler uniforms with names the shaders do not have, so both samplers read
        unit 0 and the specular map is never used on its own. That is kept unless
        ``--correct-specular`` is given.
        """
        self._active_program = shader.program
        diff_tex, spec_tex = self.textures.get(diffuse), self.textures.get(specular)
        for name, tex in ((diffuse, diff_tex), (specular, spec_tex)):
            if tex is None and name not in self._missing:
                # e.g. CAR3_TEX: the C++ indexes an unordered_map and gets an empty texture object
                self._missing.add(name)
                print(f"note: texture {name!r} is not defined (the original uses an empty texture)")
        if self.correct_specular:
            if diff_tex:
                diff_tex.use(0)
            if spec_tex:
                spec_tex.use(1)
            shader.set("texture_diffuse1", 0)
            shader.set("texture_specular1", 1)
        else:
            if diff_tex:
                diff_tex.use(TEXTURES[diffuse].slot)
            if spec_tex:
                spec_tex.use(TEXTURES[specular].slot)
        shader.set("textureCnt", texture_cnt)

    def draw(self, name: str, count: int, offset: int) -> None:
        mesh = self.meshes.get(name)
        if mesh is not None:  # an unregistered name is an empty VAO in the C++: draws nothing
            mesh.draw(count, offset, self._active_program)

    def draw_model(self, name: str, start: int = 0, end: int | None = None) -> None:
        model = self.models.get(name)
        if model is not None:
            model.draw(start, end, self._active_program)

    def bind_mall_cubemap(self, shader: Shader) -> None:
        self.mall_cubemap.use(ENV_UNIT)
        shader.set("environmentMap", ENV_UNIT)

    # --- frame -------------------------------------------------------------------------------
    def render(self, c: Controller) -> None:
        self.camera = c.camera
        cam = c.camera
        self.time = time.perf_counter()
        ctx = self.ctx
        ctx.clear(0.0, 0.0, 0.0, 1.0)

        projection = glm.perspective(glm.radians(cam.zoom), self.aspect, config.NEAR_PLANE, config.FAR_PLANE)
        view = cam.view_matrix()
        self.moving_frame_start(c)

        # ---- REF pass: the city outside the mall ----
        ref = self.ref
        self.skybox.current.use(ENV_UNIT)
        ref.set("environmentMap", ENV_UNIT)
        ref.set("refVal", 0.0)
        ref.set("projection", projection)
        ref.set("view", view)
        ref.set("shininess", 32.0)
        ref.set("alpha", 1.0)
        self.ref_light.update(cam.position, cam.front)
        self._outside_lights(c)
        self._active_program = ref.program
        world.draw_outside(self, c)

        # ---- MAIN pass: inside the mall ----
        main = self.main
        main.set("environmentMap", ENV_UNIT)
        main.set("projection", projection)
        main.set("view", view)
        main.set("shininess", 32.0)
        main.set("alpha", 1.0)
        self.main_light.update(cam.position, cam.front)
        self._active_program = main.program
        world.draw_mall(self, c)

        # ---- skybox, then the transparent objects ----
        self.skybox.set_environment(not c.is_night)
        self.skybox.draw(view, projection)
        self._active_program = ref.program
        world.draw_alpha(self, c)

    def moving_frame_start(self, c: Controller) -> None:
        """Hook for per-frame work done before drawing (car movement in driving mode)."""

    def _outside_lights(self, c: Controller) -> None:
        light = self.ref_light
        if c.is_night:
            light.num_points = 5
            light.point_specular[0] = light.point_specular[1] = light.point_specular[2] = vec3(0.05)
            light.point_position[0] = vec3(1433.98, 1437.68, -7595.11)
            light.point_position[1] = vec3(8055.57, 1024.51, 4461.24)
            light.point_position[2] = vec3(-10006.6, 1314.37, -5178.68)
            light.point_position[3] = vec3(-6293.97, 476.301, -7008.96)  # white
            light.point_position[4] = vec3(-2706.3, 500.125, -6985.35)
            light.point_color[0] = light.point_color[1] = light.point_color[2] = Color.Blue
            light.point_color[3] = light.point_color[4] = Color.WhiteSmoke
            light.point_linear[3] = light.point_linear[4] = 0.0014 * 0.01
            light.point_quadratic[3] = light.point_quadratic[4] = 0.000007 * 0.01
            light.turn_on_point()
            light.dir_light_color = vec3(0.5)
            light.turn_on_dir()
        else:
            light.dir_light_color = vec3(0.8)
            light.turn_on_dir()
            self.ref.set("numOfPoints", 0)


def _skybox_cubemap(ctx: moderngl.Context, name: str) -> moderngl.TextureCube:
    from ..config import ASSET_DIR

    base = ASSET_DIR / "objects" / "skybox" / name
    return load_cubemap(
        ctx, [base / f"{face}.jpg" for face in ("right", "left", "top", "bottom", "front", "back")]
    )
