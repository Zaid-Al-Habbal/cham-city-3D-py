"""Sound playback with pygame.mixer (port of the irrKlang code in ``ResourceManager`` and ``Renderer``).

* 19 looping world sources (mall ambience, shop music, street noise) heard with distance attenuation
  and stereo panning relative to the camera;
* footsteps while walking, the car engine loop while driving, and the mall door sounds.

The sounds are decoded in a background thread so the window opens at once; each source starts as soon
as its file is ready. Without an audio device the engine disables itself and the game runs silently.
"""

from __future__ import annotations

import threading
from pathlib import Path

import pygame

from .. import config
from .emitters import EMITTERS
from .spatial import Vec, spatial_gains

DOOR_MIN_DISTANCE = 3000.0  # irrKlang's default minimum distance was 3000 when the door sounds played
CUES = {
    "mall_door_open": "automaticdoor.wav",
    "mall_door_chime": "store-door-chime.wav",
}
FOOTSTEPS = "footsteps2.ogg"
CAR_LOOP = "lamb2.wav"
CHANNELS = 48


class AudioEngine:
    def __init__(self, root: Path | None = None):
        self.root = (root or config.ASSET_DIR) / "audio"
        self.enabled = False
        self._sounds: dict[str, pygame.mixer.Sound] = {}
        self._loaded = threading.Event()
        self._channels: dict[int, pygame.mixer.Channel] = {}  # emitter index -> playing channel
        self._oneshots: list[tuple[pygame.mixer.Channel, Vec, float]] = []
        self._car: pygame.mixer.Channel | None = None
        try:
            pygame.mixer.pre_init(44100, -16, 2, 1024)
            pygame.mixer.init()
            pygame.mixer.set_num_channels(CHANNELS)
        except pygame.error as exc:
            print(f"note: audio disabled ({exc})")
            return
        if not self.root.is_dir():
            print(f"note: audio disabled (no {self.root})")
            return
        self.enabled = True
        names = [FOOTSTEPS, CAR_LOOP, *CUES.values(), *dict.fromkeys(e.file for e in EMITTERS)]
        threading.Thread(target=self._load, args=(names,), daemon=True).start()

    def _load(self, names: list[str]) -> None:
        for name in names:
            try:
                self._sounds[name] = pygame.mixer.Sound(self.root / name)
            except (pygame.error, FileNotFoundError) as exc:
                print(f"note: could not load audio {name!r}: {exc}")
        self._loaded.set()

    def wait_until_loaded(self, timeout: float | None = None) -> bool:
        return self._loaded.wait(timeout)

    # --- per frame ---------------------------------------------------------------------------
    def update(
        self,
        listener: Vec,
        front: Vec,
        up: Vec,
        *,
        footstep: bool,
        driving: bool,
        cues: list[tuple[str, Vec]] = (),
    ) -> None:
        if not self.enabled:
            return
        self._start_ready_emitters()
        for i, channel in self._channels.items():
            emitter = EMITTERS[i]
            channel.set_volume(*spatial_gains(listener, front, up, emitter.position, emitter.min_distance))
        for name, position in cues:
            self._play_cue(name, position, listener, front, up)
        alive = []
        for channel, position, min_distance in self._oneshots:
            if channel.get_busy():
                channel.set_volume(*spatial_gains(listener, front, up, position, min_distance))
                alive.append((channel, position, min_distance))
        self._oneshots = alive
        if footstep:
            self._play_flat(FOOTSTEPS)
        self._update_car(driving)

    def _start_ready_emitters(self) -> None:
        for i, emitter in enumerate(EMITTERS):
            if i in self._channels:
                continue
            sound = self._sounds.get(emitter.file)
            if sound is None:
                continue
            channel = sound.play(loops=-1)
            if channel is not None:
                channel.set_volume(0.0, 0.0)  # the first update() sets the real volume
                self._channels[i] = channel

    def _play_cue(self, name: str, position: Vec, listener: Vec, front: Vec, up: Vec) -> None:
        sound = self._sounds.get(CUES.get(name, ""))
        channel = sound.play() if sound else None
        if channel is not None:
            channel.set_volume(*spatial_gains(listener, front, up, position, DOOR_MIN_DISTANCE))
            self._oneshots.append((channel, position, DOOR_MIN_DISTANCE))

    def _play_flat(self, name: str) -> None:
        sound = self._sounds.get(name)
        if sound:
            sound.play()

    def _update_car(self, driving: bool) -> None:
        if self._car is None:
            sound = self._sounds.get(CAR_LOOP)
            if not driving or sound is None:
                return
            self._car = sound.play(loops=-1)
        elif driving:
            self._car.unpause()
        else:
            self._car.pause()

    def shutdown(self) -> None:
        if self.enabled:
            pygame.mixer.stop()
            pygame.mixer.quit()
        self.enabled = False
