from pathlib import Path
"""A13 and the allow-list of the Seamless loader (engine/dyads/loader.py): refused fields never reach a URL or a
file open; only allow-listed (or, for the pilot, pilot) fields; arrays load without pickles."""
import numpy as np
import pytest

from engine.dyads import loader as Ld


def test_denied_fields_refused_before_any_url():
    for f in Ld.DENY_FIELDS:
        with pytest.raises(Ld.Refused):
            Ld.url("naturalistic", "train", f"movement/{f}", "V00_S0001_I00000001_P0001")
        with pytest.raises(Ld.Refused):
            Ld.check_a13(f"movement:{f.upper()}")


def test_only_allow_listed_fields_and_pilot_fields_only_for_the_pilot():
    u = Ld.url("naturalistic", "train", "movement/FAUValue", "V00_S0001_I00000001_P0001")
    assert u.endswith("/naturalistic/train/movement/FAUValue/V00_S0001_I00000001_P0001.npy")
    with pytest.raises(Ld.Refused):
        Ld.url("naturalistic", "train", "movement/head_encodings", "V00_S0001_I00000001_P0001")
    assert Ld.url("naturalistic", "train", "movement/head_encodings", "V00_S0001_I00000001_P0001", pilot=True)
    assert Ld.url("naturalistic", "train", "movement/alignment_head_rotation", "V00_S0001_I00000001_P0001")
    for f in ("movement/expression", "movement/frame_latent", "video", "audio"):
        with pytest.raises(Ld.Refused):
            Ld.url("naturalistic", "train", f, "x", pilot=True)


def test_pickles_refused(tmp_path):
    p = tmp_path / "a.npy"
    np.save(p, np.array([{"x": 1}], dtype=object), allow_pickle=True)
    with pytest.raises(ValueError):
        Ld.load_npy(p)


def test_vad_is_allowed_as_timing_numbers_only():
    import pytest

    from engine.dyads import loader as Ld
    assert Ld.url("improvised", "dev", "metadata/vad", "V00_S0644_I00000129_P0799").endswith(".jsonl")
    assert Ld.load_vad('{"start": 0.5, "end": 1.25}\n\n{"start": 2, "end": 3}\n') == [(0.5, 1.25), (2.0, 3.0)]
    with pytest.raises(Ld.Refused):
        Ld.load_vad('{"start": 0.5, "end": 1.0, "speaker_label": "x"}\n')
    with pytest.raises(Ld.Refused):
        Ld.load_vad('{"start": "0.5", "end": 1.0}\n')
    with pytest.raises(Ld.Refused):
        Ld.url("improvised", "dev", "metadata/" + Ld.DENY_FIELDS[1], "V00_S0644_I00000129_P0799")


def test_audio_once_deletes_the_file_even_on_error(tmp_path, monkeypatch):
    monkeypatch.setattr(Ld.disk, "room_bytes", lambda *a, **k: 10**12)
    seen = {}

    def opener(url, dst):
        seen["url"] = url
        Path(dst).write_bytes(b"RIFF")
    with Ld.audio_once("naturalistic", "train", "V00_S0001_I00000001_P0001", root=tmp_path, opener=opener) as p:
        assert p.exists()
        kept = p
    assert not kept.exists() and seen["url"].endswith("/naturalistic/train/audio/V00_S0001_I00000001_P0001.wav")
    with pytest.raises(RuntimeError):
        with Ld.audio_once("naturalistic", "train", "x", root=tmp_path, opener=opener) as p:
            kept = p
            raise RuntimeError("boom")
    assert not kept.exists()
    with pytest.raises(Ld.Refused):                 # the general path still refuses audio
        Ld.url("naturalistic", "train", "audio", "x")
