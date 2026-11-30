from training import prepare_manifest as M


def test_manifest_lists_train_v00_only_with_public_urls():
    fl = [{"file_id": "V00_S1_I1_P1", "label": "improvised", "split": "train"},
          {"file_id": "V00_S1_I1_P2", "label": "improvised", "split": "train"},
          {"file_id": "V01_S9_I9_P9", "label": "naturalistic", "split": "dev"}]
    out = M.rows(fl, {"V00_S1_I1_P1", "V01_S9_I9_P9"})
    assert [r["file_id"] for r in out] == ["V00_S1_I1_P1"]
    assert out[0]["vad_url"].endswith("improvised/train/metadata/vad/V00_S1_I1_P1.jsonl")
