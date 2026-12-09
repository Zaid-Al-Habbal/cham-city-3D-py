from __future__ import annotations

import moderngl
import pytest


@pytest.fixture(scope="session")
def ctx():
    """Headless OpenGL 3.3 context; tests are skipped where none can be created."""
    for backend in (None, "egl"):
        try:
            kwargs = {"backend": backend} if backend else {}
            context = moderngl.create_standalone_context(require=330, **kwargs)
            break
        except Exception:  # noqa: BLE001 - any failure means no GL here
            context = None
    if context is None:
        pytest.skip("no headless OpenGL 3.3 context available")
    yield context
    context.release()
