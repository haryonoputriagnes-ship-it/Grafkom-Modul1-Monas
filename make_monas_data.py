"""Module 1 -- deterministic Monas heritage image set (fallback input)."""
from __future__ import annotations
import argparse, csv, os
import numpy as np
from ppm_io import write_ppm
from srgb import linear_to_srgb, to_u8

W, H = 320, 240

def _monas(phase=0.0, tint=(1.0, 0.82, 0.60), view="front", light=1.0):
    y, x = np.mgrid[0:H, 0:W].astype(np.float64)
    cx = W * (0.5 + 0.18 * np.sin(phase))
    ground = 0.82 * H
    sky = np.clip(0.55 + 0.25 * (y / H), 0.2, 0.9)
    lum = sky.copy()
    tugu_top, tugu_bot = 0.22 * H, ground
    half_top, half_bot = 0.035 * W, 0.09 * W
    t = np.clip((y - tugu_top) / (tugu_bot - tugu_top), 0, 1)
    half = half_top + (half_bot - half_top) * t
    in_tugu = (y >= tugu_top) & (y <= tugu_bot) & (np.abs(x - cx) <= half)
    lum[in_tugu] = 0.78 * light
    cawan = (np.abs(x - cx) <= 0.12 * W) & (y >= 0.14 * H) & (y < 0.24 * H)
    lum[cawan] = 0.70 * light
    api = (np.abs(x - cx) <= 0.05 * W) & (y >= 0.05 * H) & (y < 0.15 * H)
    lum[api] = 0.95 * light
    lum[y >= ground] = 0.35 * light
    lum *= 1.0 + 0.08 * np.sin(2 * np.pi * (x / W) + phase)
    lin = np.dstack([lum * tint[0], lum * tint[1], lum * tint[2]])
    return to_u8(linear_to_srgb(np.clip(lin, 0, 1)))

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default="data")
    args = ap.parse_args()
    os.makedirs(args.out, exist_ok=True)
    tints = [(1.0,0.82,0.60),(0.98,0.80,0.58),(1.0,0.85,0.64),(0.95,0.78,0.55),
             (1.0,0.80,0.62),(0.97,0.83,0.60),(1.0,0.79,0.57),(0.96,0.81,0.61),
             (1.0,0.84,0.63),(0.99,0.80,0.59)]
    rows = []
    for k in range(18):
        phase = k * 0.35
        view = ["front","left","right"][k % 3]
        img = _monas(phase, tints[k % len(tints)], view, light=0.9 + 0.05*(k%4))
        name = f"monas_{k:02d}.ppm"
        n = write_ppm(os.path.join(args.out, name), img)
        rows.append((name, W, H, n, "PPM/P6",
                     f"Monas sudut {view}, fase {k}, pencahayaan konsisten"))
    with open(os.path.join(args.out, "manifest.csv"), "w", newline="") as f:
        wr = csv.writer(f)
        wr.writerow(["filename","width","height","on_disk_bytes","format","note"])
        wr.writerows(rows)
    print(f"wrote {len(rows)} images + manifest.csv to {args.out}/")

if __name__ == "__main__":
    main()
