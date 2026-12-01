"""M6's person-disjoint folds: the engine's own assignment (engine/dyads/folds.py), re-exported so every stage (A's
HMM, B's pilot and n_t, D's cross-fit) uses the same folds as the in-fold refits of the day-1 maps."""
from engine.dyads.folds import N_FOLDS, fold_of, touches_fold  # noqa: F401
