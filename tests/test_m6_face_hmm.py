"""M6 stage A's face HMM pieces (tools/mech/m6_face_hmm.py) on synthetic data."""
import numpy as np

from tools.mech import m6_face_hmm as H
from tools.mech.m6_folds import N_FOLDS, fold_of


def test_em_recovers_a_two_state_hmm():
    rng = np.random.default_rng(0)
    A = np.array([[0.97, 0.03], [0.10, 0.90]])
    T, s, x = 60000, 0, []
    for _ in range(T):
        s = rng.choice(2, p=A[s])
        x.append(rng.normal([0.0, 1.5][s], [0.6, 1.4][s]))
    x = np.array(x)
    f = H.fit_hmm(x, np.array([0, 30000, T], dtype=np.int64))
    e = f["excursion"]
    assert abs(f["mu"][e] - 1.5) < 0.1 and abs(np.sqrt(f["var"][e]) - 1.4) < 0.1
    assert abs(f["A"][e][e] - 0.90) < 0.02 and abs(f["A"][1 - e][1 - e] - 0.97) < 0.01


def test_onsets_cross_from_below_and_wait_for_the_triggering_group():
    P = np.zeros((10, 2))
    P[2:5, 0] = 0.8            # group 0 excursion, frames 2-4
    P[3:8, 1] = 0.9            # group 1 rises while group 0 is inside: not an onset
    P[6, 1] = 0.9              # after group 0 ends (frame 5), group 1 is still high: no crossing from below
    fr, gr = H.onsets(P, 0.5)
    assert fr.tolist() == [2] and gr.tolist() == [0]


def test_filtered_posterior_is_causal():
    rng = np.random.default_rng(1)
    x = rng.normal(size=200)
    args = (np.array([0.5, 0.5]), np.array([[0.9, 0.1], [0.2, 0.8]]), np.array([0.0, 1.0]), np.array([0.5, 2.0]), 1)
    p1 = H.filtered_posterior(x, *args)
    y = x.copy()
    y[150:] += 5
    p2 = H.filtered_posterior(y, *args)
    assert np.allclose(p1[:150], p2[:150]) and not np.allclose(p1[150:], p2[150:])


def test_band_power_is_causal_and_sees_1_to_4_hz():
    t = np.arange(400) / 10
    slow, nod = np.sin(2 * np.pi * 0.2 * t), np.sin(2 * np.pi * 2.0 * t)
    # a 2-s window leaks some of a 5-s drift into the band (spec: causal 2-s window, constant detrend as Welch); a
    # nod still carries several times the power (8.7x for these two)
    assert np.nanmean(H.band_power(nod)) > 5 * np.nanmean(H.band_power(slow))
    a, b = H.band_power(slow), H.band_power(np.r_[slow[:200], nod[200:]])
    assert np.allclose(a[:200], b[:200], equal_nan=True)


def test_folds_are_stable_and_cover_five():
    people = [f"V00_P{i:04d}" for i in range(500)]
    f = [fold_of(p) for p in people]
    assert set(f) == set(range(N_FOLDS)) and f == [fold_of(p) for p in people]


def test_guard_flags_a_regime_split_and_passes_an_excursion():
    split = {"excursion": 1, "A": [[0.98, 0.02], [0.02, 0.98]], "var": [0.37, 0.40]}
    exc = {"excursion": 1, "A": [[0.98, 0.02], [0.05, 0.95]], "var": [0.1, 1.0]}
    assert not H.guard(split)["triggers_onsets"] and H.guard(exc)["triggers_onsets"]


def test_robust_standardise_ignores_her_own_excursions():
    rng = np.random.default_rng(2)
    base = rng.normal(0, 1, 9000)
    ref = np.r_[base, rng.normal(0, 10, 1000)]
    z = H.robust_standardise(base, ref)
    plain = (base - ref.mean()) / ref.std()        # her excursions would set her scale: about 0.3 here
    assert 0.85 < np.std(z) < 1.15 and np.std(z) > 2.5 * np.std(plain)


def test_event_streams_risk_and_marks():
    from tools.mech import m6_events as E
    P = np.zeros((12, 2))
    P[3:6, 0] = 0.9
    fr, gr, risk = E.face_onsets(P, 0.5, np.array([True, True]))
    assert fr.tolist() == [3] and gr.tolist() == [0]
    assert risk.tolist() == [True] * 4 + [False] * 2 + [True] * 6          # inside frames 4-5; back at risk at 6
    fr2, _, _ = E.face_onsets(P, 0.5, np.array([False, True]))            # a guarded group triggers nothing
    assert fr2.tolist() == []
