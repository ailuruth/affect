"""The viseme track: lips close on p/b/m, the jaw opens on open vowels, rounding on o/u, silence relaxes the mouth;
the rig takes the larger of track and channels."""
import numpy as np

from engine.boundary.face_map import ARKIT_52
from engine.config.channels import TABLE
from engine.output.rig import render_frame
from engine.output.visemes import FPS, track

J, C, P = ARKIT_52.index("jawOpen"), ARKIT_52.index("mouthClose"), ARKIT_52.index("mouthPucker")


def test_shapes_follow_the_phonemes_and_silence_relaxes():
    tr = track([("bɑ", 0.0, 0.4), ("u", 1.0, 1.2)], 2.0)
    at = lambda t: tr[int(t * FPS)]  # noqa: E731
    assert at(0.1)[C] > 0.3 and at(0.3)[J] > 0.3            # b then ɑ
    assert at(0.7)[J] < 0.05                                 # the gap between words
    assert at(1.1)[P] > 0.3                                  # u is rounded
    assert not tr[int(1.6 * FPS):].any()


def test_marks_have_no_shape_and_rig_takes_the_larger():
    assert not track([("ˈ,?", 0.0, 0.5)], 1.0).any()
    vis = np.zeros(52)
    vis[J] = 0.4
    u = np.zeros(len(TABLE.codes))
    u[TABLE.index("JO")] = 0.2
    u[TABLE.index("LP")] = 0.5
    f = render_frame(u, 0.0, viseme=vis)
    assert f["bs"][J] == 0.4 and f["bs"][ARKIT_52.index("mouthSmileLeft")] == 0.5
