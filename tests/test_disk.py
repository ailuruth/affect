"""The operator's disk limits (engine/config/disk.py; answer of 2026-11-30): 26 GiB always free, the engine's own
files at most about 40 GB; the room to write is the smaller of the two."""
import collections

from engine.config import disk

Usage = collections.namedtuple("Usage", "total used free")
GIB = 1024 ** 3


def test_floor_is_fixed_not_a_fraction():
    assert disk.FLOOR_BYTES == 26 * GIB and disk.ENGINE_MAX_BYTES == 40 * 10 ** 9
    small, large = Usage(100 * GIB, 70 * GIB, 30 * GIB), Usage(4000 * GIB, 3970 * GIB, 30 * GIB)
    assert disk.above_floor_bytes(".", lambda p: small) == disk.above_floor_bytes(".", lambda p: large) == 4 * GIB


def test_room_is_the_smaller_of_floor_and_engine_cap():
    roomy = lambda p: Usage(1000 * GIB, 100 * GIB, 900 * GIB)  # noqa: E731
    assert disk.room_bytes(".", roomy, engine_use=39 * 10 ** 9) == 10 ** 9          # the cap binds
    tight = lambda p: Usage(1000 * GIB, 973 * GIB, 27 * GIB)  # noqa: E731
    assert disk.room_bytes(".", tight, engine_use=0) == GIB                          # the floor binds
    assert disk.room_bytes(".", lambda p: Usage(1, 1, 0), engine_use=0) < 0
