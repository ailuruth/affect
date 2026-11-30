import zipfile

from tools import install_avatar as M


def test_check_accepts_the_export_layout_and_names_what_is_missing(tmp_path):
    good = tmp_path / "front.zip"
    with zipfile.ZipFile(good, "w") as z:
        for f in ("skin.glb", "offset.ply", "animation.glb", "vertex_order.json"):
            z.writestr(f"front/{f}", b"x")
        z.writestr("__MACOSX/._front", b"x")
    assert M.check(good) == []
    bad = tmp_path / "bad.zip"
    with zipfile.ZipFile(bad, "w") as z:
        z.writestr("front/skin.glb", b"x")
    assert M.check(bad) == ["missing offset.ply", "missing animation.glb"]
