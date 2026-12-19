"""Audio: spatial maths, the emitter table and a smoke test of the mixer with a dummy device."""

from __future__ import annotations

import os

os.environ.setdefault("SDL_AUDIODRIVER", "dummy")

import math  # noqa: E402
import struct  # noqa: E402
import wave  # noqa: E402

import pytest  # noqa: E402

from cham_city.audio.emitters import EMITTERS  # noqa: E402
from cham_city.audio.spatial import attenuation, pan_gains, spatial_gains  # noqa: E402

FRONT, UP = (0.0, 0.0, -1.0), (0.0, 1.0, 0.0)  # looking down -z, right-handed: +x is on the right


def test_emitter_table_matches_cpp():
    assert len(EMITTERS) == 19
    assert EMITTERS[0].file == "mall.wav" and EMITTERS[0].min_distance == 1600.0
    assert [e.min_distance for e in EMITTERS[1:17]] == [70.0] * 16
    assert [e.min_distance for e in EMITTERS[17:]] == [3000.0] * 2
    assert EMITTERS[17].position == (17154.4, -371.344, -18500.8)


def test_attenuation():
    assert attenuation(0.0, 70.0) == 1.0 and attenuation(70.0, 70.0) == 1.0
    assert attenuation(700.0, 70.0) == pytest.approx(70.0 / 700.0)
    assert attenuation(1e6, 70.0) > 0.0  # never silent, like irrKlang without a max distance


def test_pan_is_constant_power_and_centred():
    assert pan_gains(0.0) == (1.0, 1.0)
    left, right = pan_gains(-1.0)
    assert left == 1.0 and right == pytest.approx(0.0, abs=1e-9)
    left, right = pan_gains(0.5)
    assert right > left


def test_source_on_the_right_is_louder_on_the_right():
    left, right = spatial_gains((0, 0, 0), FRONT, UP, (500.0, 0.0, 0.0), 70.0)
    assert right > left
    left, right = spatial_gains((0, 0, 0), FRONT, UP, (-500.0, 0.0, 0.0), 70.0)
    assert left > right
    left, right = spatial_gains((0, 0, 0), FRONT, UP, (0.0, 0.0, -500.0), 70.0)
    assert left == pytest.approx(right)


def test_turning_around_swaps_channels():
    behind = spatial_gains((0, 0, 0), (0.0, 0.0, 1.0), UP, (500.0, 0.0, 0.0), 70.0)
    assert behind[0] > behind[1]


def write_tone(path, seconds=0.2):
    with wave.open(str(path), "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(22050)
        w.writeframes(
            b"".join(struct.pack("<h", int(8000 * math.sin(i / 8))) for i in range(int(22050 * seconds)))
        )


def test_engine_plays_with_dummy_device(tmp_path):
    from cham_city.audio.engine import CAR_LOOP, CUES, FOOTSTEPS, AudioEngine

    audio_dir = tmp_path / "audio"
    audio_dir.mkdir()
    for name in {FOOTSTEPS, CAR_LOOP, *CUES.values(), *(e.file for e in EMITTERS)}:
        write_tone(audio_dir / name, 1.0)  # a wav under an .ogg name: SDL_mixer sniffs the content
    engine = AudioEngine(tmp_path)
    try:
        assert engine.enabled
        assert engine.wait_until_loaded(30)
        pos = (-4500.0, -300.0, -3000.0)
        engine.update(pos, FRONT, UP, footstep=True, driving=False, cues=[("mall_door_open", pos)])
        assert len(engine._channels) == 19  # every emitter is playing
        assert all(c.get_busy() for c in engine._channels.values())
        assert engine._oneshots  # the door sound
        engine.update(pos, FRONT, UP, footstep=False, driving=True)
        assert engine._car is not None and engine._car.get_busy()
        engine.update(pos, FRONT, UP, footstep=False, driving=False)
    finally:
        engine.shutdown()


def test_engine_is_silent_without_assets(tmp_path):
    from cham_city.audio.engine import AudioEngine

    engine = AudioEngine(tmp_path)
    assert not engine.enabled
    engine.update((0, 0, 0), FRONT, UP, footstep=True, driving=True)  # must not raise
