"""Person-disjoint folds over splits_v3 train people (M6, research/mechanism/measurements/state-uptake.md §5): five
folds by a stable hash of the person key (engine/dyads/calibrate.person_of). With AFFECT_FOLD=k set, every fit
script's training side (fit_lambda.train_paths) leaves out each interaction that touches a person of fold k, in both
roles, and every fitted file is read from and written to ~/affect-models/fitted_fold{k}/ (engine/boundary/embed.py
FITTED_DIR). Unset, nothing changes: the live engine never sets it."""
from __future__ import annotations

import hashlib

N_FOLDS = 5


def fold_of(person: str) -> int:
    return int(hashlib.sha256(person.encode()).hexdigest()[:8], 16) % N_FOLDS


def touches_fold(pair_people, k: int) -> bool:
    return any(fold_of(p) == k for p in pair_people)
