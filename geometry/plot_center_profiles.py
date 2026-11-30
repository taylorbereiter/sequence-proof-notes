"""Render the center-dependent Fourier coefficient in three radius regimes."""
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

out = Path(__file__).resolve().parent
N = 512
K = 220
freq = np.rint(np.fft.fftfreq(N)*N).astype(int)
x, y = np.meshgrid(freq, freq)
length = np.sqrt(x*x + y*y)
inside = (length > 0) & (length <= K)
weight = np.divide(1, np.pi**2 * length**2.5, out=np.zeros_like(length), where=inside)
phase0 = np.full_like(length, -1/np.sqrt(2))
phase_half = phase0 * (1-2*((x+y) % 2))
phase_actual = np.cos(2*np.pi*(72231/50)*length - 5*np.pi/4)
fig, axes = plt.subplots(1, 3, figsize=(10.6, 3.65), layout="constrained")
names = ["Half-cell center favored", "Lattice-site center favored", "A center off every mirror"]
for axis, phase, name in zip(axes, [phase0, phase_half, phase_actual], names):
    values = np.fft.ifft2(weight*phase).real*N*N
    gap = values.max()-values
    # Include the final row and column to show the periodic cell continuously.
    gap = gap[:N//2+1, :N//2+1]
    gap = np.ma.masked_where(np.tri(N//2+1, k=-1, dtype=bool), gap)
    scale = plt.colormaps["viridis_r"].copy()
    scale.set_bad("#f5f6f7")
    pic = axis.imshow(gap, extent=[-.5/N,.5+.5/N,-.5/N,.5+.5/N], origin="lower", cmap=scale,
                      vmin=0, vmax=.4, interpolation="nearest", aspect="equal")
    axis.plot([0,.5,.5,0],[0,0,.5,0], color="#424952", lw=.8, clip_on=False)
    axis.set(xticks=[0,.25,.5], yticks=[0,.25,.5], xlim=(0,.5), ylim=(0,.5),
             xlabel="Horizontal center coordinate")
    axis.set_title(name, fontsize=11)
axes[0].set_ylabel("Vertical center coordinate")
axes[2].plot(7/32, 3/32, marker="o", ms=7, mfc="none", mec="#b51c37", mew=1.6)
cbar = fig.colorbar(pic, ax=axes, orientation="horizontal", shrink=.65, aspect=38,
                    pad=.05, extend="max")
cbar.set_label("Loss relative to the largest coefficient in each panel", fontsize=10)
fig.savefig(out/"square-center-profiles.png", dpi=165, facecolor="white")
