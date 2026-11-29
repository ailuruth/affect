"""The ASR normaliser: the same function on live and recorded text; laughter, fillers and bracketed events go."""
from engine.boundary.asr.normaliser import normalise, normalise_words


def test_laughter_fillers_and_events_removed():
    assert normalise("I got fired, haha. [laughter] Um, yeah... HAHAHA lol") == "i got fired yeah"
    assert normalise("Oh no (coughs) that's 25 dollars!") == "oh no that's 25 dollars"
    assert normalise("hehe hah ho") == "ho"                 # a single "ho" is a word, not a laugh token


def test_word_indices_are_kept_for_timestamps():
    assert normalise_words(["Well,", "uh", "haha", "OK."]) == [(0, "well"), (3, "ok")]
