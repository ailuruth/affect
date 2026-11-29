"""Download allow-listed Seamless feature files for a list of file_ids, within the operator's disk limits (answer of
2026-11-30: always at least 26 GB free, read as 26 GiB; the engine's own files at most about 40 GB), checked before
every file. Never fetches video, audio or classifier fields."""
import csv, json, os, shutil, sys, urllib.request
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
from engine.config import disk  # noqa: E402
BASE = "https://dl.fbaipublicfiles.com/seamless_interaction"
ROOT = "research/data/seamless/s3"
ALLOW = ("movement/FAUValue", "movement/is_valid", "metadata/transcript", "metadata/vad")
EXT = {"movement/FAUValue": "npy", "movement/is_valid": "npy", "metadata/transcript": "jsonl", "metadata/vad": "jsonl"}
DENY = ("emotion", "Emotion", "mp4", "wav", "is_occluded")
def room(path=ROOT):
    return disk.room_bytes(path)
def fetch(label, split, file_id):
    for field in ALLOW:
        url = f"{BASE}/{label}/{split}/{field}/{file_id}.{EXT[field]}"
        assert field in ALLOW and not any(d in url for d in DENY), url
        dst = os.path.join(ROOT, label, split, field, f"{file_id}.{EXT[field]}")
        if os.path.exists(dst): continue
        if room() <= 0: sys.exit(f"STOP: no room within the disk limits ({room() / 1e9:.2f} GB)")
        os.makedirs(os.path.dirname(dst), exist_ok=True); tmp = dst + ".part"
        urllib.request.urlretrieve(url, tmp); os.replace(tmp, dst)
if __name__ == "__main__":
    ids = json.load(open(sys.argv[1]))  # list of [label, split, file_id]
    for label, split, fid in ids: fetch(label, split, fid)
