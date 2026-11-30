"""M6's person-disjoint folds (research/mechanism/measurements/state-uptake.md §5): five folds over splits_v3 train
people, by a stable hash of the person key (engine/dyads/calibrate.person_of), so every stage (A's HMM, B's pilot,
D's cross-fit) uses the same assignment without a stored table. A held-out person's every interaction leaves the
training side in both roles: callers exclude any interaction that touches a person of the held-out fold."""
from __future__ import annotations

import hashlib

N_FOLDS = 5


def fold_of(person: str) -> int:
    return int(hashlib.sha256(person.encode()).hexdigest()[:8], 16) % N_FOLDS
