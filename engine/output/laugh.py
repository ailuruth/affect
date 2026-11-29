"""The laugh synthesizer (spec §1.7; S47; innate body): a parametric source-filter voice driven only by the agent's
rendered y_BU_L, y_RHY and y_BRE (A9), at 30-Hz control frames.

- Source: glottal pulses (Rosenberg shape) at the agent's own voice median F0, with a small jitter; amplitude from
  y_BU_L; 4-6 Hz amplitude modulation (5 Hz, `laugh_synth_body`) whose depth is y_RHY / y_BU_L (RHY = r BU, so the
  ratio is the modulation depth r); breath noise in its band from y_BRE, under the same modulation.
- Filter: three resonators of an open vowel.
- Floor: a frame in which every input is below θ_L = 0.04 is exact silence. There is no sob source: y_BU_S never
  reaches this module.
State (pulse phase, filter memory, modulation phase) runs across calls, so 30-Hz frames join without clicks.
"""
from __future__ import annotations

import numpy as np
from scipy.signal import butter, lfilter, sosfilt

from engine.config.innate import ENTRIES

_B = ENTRIES["laugh_synth_body"].value
FLOOR = float(ENTRIES["laugh_synth_floor"].value)
CTRL_HZ = 30.0


def _resonator(f, bw, fs):
    r = np.exp(-np.pi * bw / fs)
    c = 2 * r * np.cos(2 * np.pi * f / fs)
    return np.array([1 - r]), np.array([1.0, -c, r * r])


class LaughSynth:
    def __init__(self, f0_hz: float, fs: int = 24000, seed: int = 0):
        self.fs, self.f0 = fs, float(f0_hz)
        self.n = int(round(fs / CTRL_HZ))
        self.rng = np.random.default_rng(seed)
        self.res = [_resonator(f, bw, fs) for f, bw in zip(_B["formants_hz"], _B["bandwidths_hz"])]
        self.zres = [np.zeros(2) for _ in self.res]
        self.breath = butter(4, _B["breath_band_hz"], btype="band", fs=fs, output="sos")
        self.zbreath = np.zeros((self.breath.shape[0], 2))
        self.pulse_phase = 0.0
        self.t = 0.0
        self.kv, self.kn = self._unit_gains()

    def _unit_gains(self) -> tuple:
        """1 / RMS of one second of unit voiced source and unit breath noise through the filters, so the output
        level is set by the inputs alone (about gain x input RMS)."""
        probe = LaughSynth.__new__(LaughSynth)
        probe.__dict__.update({k: v for k, v in self.__dict__.items() if k not in ("kv", "kn")})
        probe.zres = [np.zeros(2) for _ in self.res]
        probe.zbreath = np.zeros_like(self.zbreath)
        probe.pulse_phase = 0.0
        v = probe._filter(probe._pulses(self.fs))
        # breath noise is aspiration: band-limited, not vowel-filtered (as in `frame`)
        n, _ = sosfilt(self.breath, np.random.default_rng(1).standard_normal(self.fs), zi=np.zeros_like(self.zbreath))
        return 1.0 / float(np.sqrt(np.mean(v[self.fs // 10:] ** 2))), 1.0 / float(np.sqrt(np.mean(n[self.fs // 10:] ** 2)))

    def _filter(self, x):
        for k, (b, a) in enumerate(self.res):
            x, self.zres[k] = lfilter(b, a, x, zi=self.zres[k])
        return x

    def _pulses(self, n: int) -> np.ndarray:
        """Rosenberg glottal flow derivative at f0 with jitter, phase kept across calls."""
        out = np.zeros(n)
        f = self.f0 * (1 + _B["jitter"] * self.rng.standard_normal())
        ph = self.pulse_phase + np.cumsum(np.full(n, f / self.fs))
        frac = ph % 1.0
        open_q = 0.6
        rise = frac < open_q * 0.66
        fall = (frac >= open_q * 0.66) & (frac < open_q)
        out[rise] = 0.5 * (1 - np.cos(np.pi * frac[rise] / (open_q * 0.66)))
        out[fall] = np.cos(np.pi / 2 * (frac[fall] - open_q * 0.66) / (open_q * 0.34))
        self.pulse_phase = float(ph[-1] % 1.0)
        return np.diff(np.concatenate([[0.0], out]))

    def frame(self, bu_l: float, rhy: float, bre: float) -> np.ndarray:
        """One 30-Hz control frame -> fs/30 samples."""
        n = self.n
        t = self.t + np.arange(n) / self.fs
        self.t += n / self.fs
        if max(bu_l, rhy, bre) < FLOOR:
            return np.zeros(n, dtype=np.float32)
        depth = float(np.clip(rhy / bu_l, 0.0, 1.0)) if bu_l > 1e-9 else 0.0
        am = 1.0 - depth + depth * (0.5 + 0.5 * np.sin(2 * np.pi * _B["am_hz"] * t)) ** 2
        voiced = self._filter(self._pulses(n)) * self.kv * max(bu_l, 0.0) * am
        noise, self.zbreath = sosfilt(self.breath, self.rng.standard_normal(n), zi=self.zbreath)
        x = voiced + noise * self.kn * max(bre, 0.0) * am
        return np.tanh(x * _B["gain"]).astype(np.float32)           # a soft limit: rare peaks round off, never crack

    def render(self, frames) -> np.ndarray:
        """[n, 3] control frames (y_BU_L, y_RHY, y_BRE) -> audio."""
        return np.concatenate([self.frame(*map(float, f)) for f in np.asarray(frames, dtype=float)])
