import numpy as np
from ppm_io import write_ppm

W, H = 512, 128
x = np.arange(W)
f = np.linspace(0.1, 0.9, W)
phase = 2 * np.pi * np.cumsum(f)
pattern = 0.5 + 0.45 * np.sin(phase)
img = np.tile((np.clip(pattern, 0, 1) * 255).astype(np.uint8), (H, 1))
write_ppm("data/alias_sweep.pgm", img)
write_ppm("data/alias_sweep_naive.pgm", img[::2, ::2])
filt = img.reshape(H//2, 2, W//2, 2).mean(axis=(1, 3)).astype(np.uint8)
write_ppm("data/alias_sweep_filtered.pgm", filt)
print("wrote alias_sweep*.pgm")
