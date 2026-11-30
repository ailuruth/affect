"""Population reader inputs: the speaker's own read over the 20 s after his utterance; the topic one-hot follows the
encoder's rule (largest |coordinate| of the first 16; slot 0 for no words)."""
import numpy as np

from engine.dyads import fit_popreader as F


def test_speaker_target_window():
    r = np.zeros((400, 3))
    r[110:310] = [0.3, 0.2, 0.1]                              # 11-31 s
    tr = [{"end": 11.0, "transcript": "I lost my keys."}, {"end": 30.0, "transcript": "ok then"}]
    out = F.speaker_targets(tr, r, np.ones(400, bool))
    assert [t for t, _ in out] == ["i lost my keys"]           # the second window runs past the recording
    assert np.allclose(out[0][1], [0.3, 0.2, 0.1])


def test_topic_onehot_rule():
    E = np.zeros((2, 64), np.float32)
    E[0, 5] = -0.9
    E[0, 3] = 0.5
    X = F.inputs(E)
    assert X.shape == (2, 80) and X[0, 64 + 5] == 1.0 and X[0, 64:].sum() == 1.0 and X[1, 64] == 1.0
