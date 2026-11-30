"""Evaluate the constant-width construction and its homogeneous centroid.

The paper's quantitative estimates certify epsilon=1e-6. The numerical
radius-of-curvature and amplitude checks here are diagnostics for trying
larger amplitudes in polyhedral discretizations.
"""
import argparse
import numpy as np
from numpy.polynomial.legendre import leggauss


def longitude_frame(z):
    q = z*(3-z*z)/2
    phase = np.pi*q
    q1 = 1.5*(1-z*z)
    q2 = -3*z
    c, s = np.cos(phase), np.sin(phase)
    k = np.sqrt(3)*c
    k1 = -np.sqrt(3)*s*np.pi*q1
    k2 = -np.sqrt(3)*(c*(np.pi*q1)**2+s*np.pi*q2)
    den = 1+k*k
    e = np.stack(((k*k-1)/den, 2*k/den), axis=-1)
    perp = np.stack((-e[...,1],e[...,0]),axis=-1)
    a1 = -2*k1/den
    a2 = -2*k2/den+4*k*k1*k1/den**2
    return e, perp*a1[...,None], perp*a2[...,None]-e*(a1*a1)[...,None]


def support(directions, epsilon=1e-6, geometry=False):
    """Return h or (h, X, radius operator) for unit normal rows."""
    u = np.asarray(directions, dtype=float)
    z = u[...,2]
    e, e1, e2 = longitude_frame(z)
    xy = u[...,:2]
    inner = lambda a,b: np.sum(a*b,axis=-1)
    f = inner(xy,e)
    h = 1+epsilon*f
    if not geometry:
        return h
    fz = inner(xy,e1)
    ambient_grad = np.concatenate((e,fz[...,None]),axis=-1)
    y = ambient_grad-(z*fz)[...,None]*u
    x = u+epsilon*y
    # Orthonormal longitude and meridian vectors in the tangent plane.
    r = np.sqrt(np.maximum(0,1-z*z))
    theta = np.arctan2(xy[...,1],xy[...,0])
    c, s = np.cos(theta), np.sin(theta)
    en = np.stack((-s,c),axis=-1)
    er = np.stack((c,s),axis=-1)
    h00 = -z*fz
    h01 = r*inner(en,e1)
    h11 = h00-2*z*r*inner(er,e1)+r*r*inner(xy,e2)
    a = np.stack((np.stack((h00,h01),axis=-1),
                  np.stack((h01,h11),axis=-1)),axis=-2)
    return h,x,np.eye(2)+epsilon*a


def centroid_coefficients(nz=160, nt=32):
    z, weight = leggauss(nz)
    zz, tt = np.meshgrid(z, 2*np.pi*np.arange(nt)/nt, indexing="ij")
    rr = np.sqrt(1-zz*zz)
    u = np.stack((rr*np.cos(tt),rr*np.sin(tt),zz),axis=-1)
    h, x, b = support(u,1,True)
    a = b-np.eye(2)
    f, y = h-1, x-u
    det, trace = np.linalg.det(a), np.trace(a,axis1=-2,axis2=-1)
    w = 2*np.pi/nt*weight[:,None]
    vol2 = np.sum(w*(det+f*trace))/3
    integrand = (u*f[...,None]+y)*det[...,None]+y*(f*trace)[...,None]
    m3 = np.sum(w[...,None]*integrand,axis=(0,1))/4
    return vol2,m3


def diagnose(eps,nz=512,nt=128):
    v2,m3 = centroid_coefficients()
    c = eps**3*m3/(4*np.pi/3+v2*eps**2)
    z = np.linspace(-1,1,nz+1)
    zz,tt = np.meshgrid(z,2*np.pi*np.arange(nt)/nt,indexing="ij")
    rr = np.sqrt(1-zz*zz)
    u = np.stack((rr*np.cos(tt),rr*np.sin(tt),zz),axis=-1)
    h, x, b = support(u,eps,True)
    width_error = abs(h+support(-u,eps)-2).max()
    radii = np.linalg.eigvalsh(b)
    positive = np.linspace(1.e-7,1,5001)
    e,e1,_ = longitude_frame(positive)
    d = c[:2]/eps
    slope = np.sum((e-d)**2,axis=-1)+(1-positive**2)*(e1@d)/positive
    return dict(epsilon=eps, centroid=c.tolist(),
                width_error=float(width_error), min_radius=float(radii.min()),
                min_negative_slope_over_height=float(slope.min()))


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("epsilon",nargs="*",type=float,default=[1e-6,.005,.01,.015,.02,.03])
    args=ap.parse_args()
    print("Volume and moment coefficients", centroid_coefficients())
    for eps in args.epsilon:
        print(diagnose(eps))
