"""Exact constants for the volume and centroid of the forced tetrahedron."""
from fractions import Fraction as F


def main():
    c=F(1733,5000)
    # cos(pi/5)^5 = (11+5 sqrt(5))/64.
    assert 64*c>11 and (64*c-11)**2>125
    threshold=(F(3,4)-2*c)/(c-F(1,4))
    assert threshold==F(284,483)>1-F(3,4)**3==F(37,64)
    assert threshold-F(37,64)==F(305,30912)
    assert threshold*F(199,200)**3>F(37,64)
    print('PASS. The tetrahedron volume fraction exceeds 284/483, above the largest centroid-halfspace fraction 37/64.')


if __name__=='__main__':
    if not __debug__:raise RuntimeError('Run without -O')
    main()
