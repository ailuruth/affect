"""Turn model samples: silences in the union of both people's words; both perspectives; targets."""
import numpy as np

from engine.dyads import fit_turns as F


class KN:
    def prob(self, a, b, w):
        return 0.8 if b == "late" else 0.1


def test_silences_and_samples():
    a = F.words_of([{"words": [{"word": "The", "start": 0.0, "end": 0.3}, {"word": "bus", "start": 0.35, "end": 0.6},
                                {"word": "late?", "start": 0.65, "end": 1.0}], "transcript": "The bus late?"}])
    b = F.words_of([{"words": [{"word": "Yes.", "start": 2.0, "end": 2.4}], "transcript": "Yes."}])
    sil = F.silences(a, b)
    assert len(sil) == 1 and sil[0][:4] == (1.0, 2.0, 0, 1) and sil[0][5] is True
    T = 30
    person = lambda w: (np.zeros((T, 17)), np.zeros((T, 3)), np.ones(T, bool), w)  # noqa: E731
    X, ye, yh = F.conversation_samples([person(a), person(b)], KN())
    # samples at 0.2 and 0.7 s into the 1-s silence, from each side: 4 rows of 64
    assert X.shape == (4, 64) and np.allclose(X[:, 0], [0.2, 0.7, 0.2, 0.7])
    assert np.allclose(ye, 1.0)                                  # the other person spoke next
    # rows: agent's place = a (0.2 s, 0.7 s), then = b; only b, 0.7 s in, starts within the next 0.5 s (2.0 <= 2.2)
    assert np.allclose(yh, [0, 0, 0, 1])
    assert np.allclose(X[:, 3], [1, 1, 0, 0]) and np.allclose(X[:, 2], 1) and np.allclose(X[:, 1], 0.8)          # his last word "late?" normalises to "late"
