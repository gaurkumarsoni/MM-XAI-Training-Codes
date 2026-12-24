"""Collect only the E-DAIC *audio* feature CSVs (6 per participant) into one folder for a private Kaggle dataset.

Usage (on your PC, where the full E-DAIC is extracted):
    python collect_edaic_audio_features.py  "<E-DAIC root folder>"  "<output folder>"

It copies files, never moves or deletes anything. Visual files (.mat, OpenFace, BoVW) are skipped.
Upload the output folder (or a zip of it) to Kaggle as a PRIVATE dataset: the E-DAIC licence forbids sharing.
"""
import os, sys, shutil, re
from collections import Counter

SUFFIXES = ["_OpenSMILE2.3.0_egemaps.csv", "_OpenSMILE2.3.0_mfcc.csv",
            "_BoAW_openSMILE_2.3.0_eGeMAPS.csv", "_BoAW_openSMILE_2.3.0_MFCC.csv",
            "_densenet201.csv", "_vgg16.csv"]

def main(root, out):
    os.makedirs(out, exist_ok=True)
    count, size, pids = Counter(), 0, set()
    for d, _, files in os.walk(root):
        for f in files:
            for s in SUFFIXES:
                if f.endswith(s) and re.fullmatch(r"\d+", f[: -len(s)]):
                    dst = os.path.join(out, f)
                    if not os.path.exists(dst):
                        shutil.copy2(os.path.join(d, f), dst)
                    count[s] += 1; size += os.path.getsize(dst); pids.add(int(f[: -len(s)]))
    print(f"participants: {len(pids)} | total size: {size / 1e9:.1f} GB")
    for s in SUFFIXES:
        print(f"  {s:38s} {count[s]}")
    if len(set(count.values())) > 1 or len(count) < len(SUFFIXES):
        print("WARNING: not every participant has all 6 files (notebook 02c reports and handles missing ones).")

if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    main(sys.argv[1], sys.argv[2])
