"""Exact integer replay for every pair of Reshetov's fourteen wall directions."""
from fractions import Fraction
from itertools import combinations

# Alexander Reshetov, A unistable polyhedron with 14 faces, Appendix A, p. 19.
NORMALS = [(19,70,-410),(0,289,-186),(-26,-389,-2),(-6,207,-331),
           (13,-329,101),(1,-167,233),(-5,-263,181),(0,-73,253),
           (-27,-85,-443),(0,107,201),(0,181,103),(0,287,-27),
           (32,-394,-134),(0,18,244)]


def dot(a,b):
    return sum(x*y for x,y in zip(a,b))


def cross(a,b):
    return (a[1]*b[2]-a[2]*b[1], a[2]*b[0]-a[0]*b[2], a[0]*b[1]-a[1]*b[0])


def check():
    edge_axis = (1000,33,-78)
    rotation_axis = (1000,156,42)
    chord = Fraction(7,1000)
    cosines = []
    for a,b in combinations(NORMALS,2):
        e = cross(a,b)
        assert any(e)
        cosine_sq = Fraction(dot(e,edge_axis)**2,dot(e,e)*dot(edge_axis,edge_axis))
        assert cosine_sq > Fraction(3,4)
        cosines.append(cosine_sq)

        # The distance to the boundary of the 45-degree cone is
        # (abs(axis.e) - norm(axis cross e)) / (sqrt(2) * norm(axis)).
        u = rotation_axis
        axial_sq = dot(e,u)**2
        radial_sq = dot(cross(u,e),cross(u,e))
        error_sq = 8*chord**2*dot(u,u)*dot(a,a)*dot(b,b)
        difference = axial_sq-radial_sq-error_sq
        assert difference > 0 and difference**2 > 4*radial_sq*error_sq
    assert len(cosines)==91
    print('Verified 91 wall pairs, minimum squared edge cosine',min(cosines))
    print('Every edge lies within 30 degrees. Independent unit-normal changes of 7/1000 retain the 45-degree test.')


if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable Python assertions')
    check()
