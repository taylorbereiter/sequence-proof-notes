"""Reproduce the 3,218-site exchange and its limiting tangent profiles."""
from math import sqrt
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

from certify_more_disk_exceptions import CASES, common_core_and_ring


def main():
    n = 3218
    (a,b,d), removed, added, _, _, _, _ = CASES[n]
    core, ring = common_core_and_ring(n)
    candidates = core + [(x,y) for x,y,_ in ring]
    def rank(point):
        x,y = point
        return (d*(x*x+y*y)-2*a*x-2*b*y, -x, -y)
    points = sorted(candidates, key=rank)[:n]
    assert removed in points and added not in points

    fig, axes = plt.subplots(1, 2, figsize=(9, 3.85),
                             gridspec_kw={"width_ratios":[1, 1.15]})
    ax, profile = axes
    x,y = zip(*points)
    ax.scatter(x,y,s=1.1,color="#87959e",linewidths=0,rasterized=True)
    ax.scatter(*removed,s=80,marker="x",linewidths=2,color="#b44236",zorder=4)
    ax.scatter(*added,s=62,marker="+",linewidths=2,color="#007166",zorder=4)
    ax.text(removed[0]+3,removed[1]-2,"removed",color="#a12b23",va="top")
    ax.text(added[0]+3,added[1]+1,"added",color="#00675b")
    ax.set_aspect("equal")
    ax.set_xlim(-38,38)
    ax.set_ylim(-41,41)
    ax.set_title("One exchange at 3,218 points",loc="left")
    ax.axis("off")
    t=np.linspace(-.5,.5,601)
    harmonics=np.arange(1,2049)
    basis=np.sin(2*np.pi*t[:,None]*harmonics)/(np.pi*harmonics**1.5)
    for f,color in zip((.10,.35,.70),("#01675f","#394c8a","#ad4c28")):
        profile.plot(t,basis@np.cos(2*np.pi*harmonics*f-np.pi/4),
                     color=color,lw=1.6,label=f"f = {f:.2f}")
    profile.axhline(0,color="#91999c",lw=.7)
    profile.set_xlabel("Center coordinate  t")
    profile.set_ylabel("Normalized score difference  G(f,t)")
    profile.set_title("The boundary profile",loc="left")
    profile.set_xlim(-.5,.5)
    profile.spines[["top","right"]].set_visible(False)
    profile.legend(frameon=False,fontsize=8,ncol=3,loc="lower center",
                   bbox_to_anchor=(.5,-.35))
    fig.subplots_adjust(left=.06,right=.97,top=.89,bottom=.24,wspace=.3)
    fig.savefig(Path(__file__).with_name("single-disk-exchange.png"),dpi=175)


if __name__=="__main__":
    main()
