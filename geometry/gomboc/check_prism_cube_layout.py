"""Classify the two-triangle, seven-quadrilateral layouts in the 633-type atlas."""
from collections import Counter
from pathlib import Path
import json,sys


def edges(faces):
    return {tuple(sorted((a,b))) for f in faces for a,b in zip(f,f[1:]+f[:1])}


def cycle(f):
    items=tuple(f)
    return min(u[i:]+u[:i] for u in (items,items[::-1]) for i in range(len(u)))


def check(maps):
    assert len(maps)==633
    cross_counts=Counter();selected=[];separated=[];five=Counter();double=[]
    disjoint_by_count={}
    triangles_with_three_simple_corners=[]
    triangles_without_simple_corners=[]
    one_common_corner=[]
    shared_edge_degrees={}
    for m,faces in enumerate(maps):
        if sorted(map(len,faces))!=[3,3,4,4,4,4,4,4,4]:continue
        degree=Counter(v for e in edges(faces) for v in e)
        assert max(degree.values())<=5
        heavy=sum(v==5 for v in degree.values());five[heavy]+=1
        if heavy>=2:double.append(m)
        tri=[set(f) for f in faces if len(f)==3];a,b=tri
        for face in tri:
            if all(degree[v]==3 for v in face):
                triangles_with_three_simple_corners.append((m,tuple(sorted(face))))
            if all(degree[v]>=4 for v in face):
                triangles_without_simple_corners.append((m,tuple(sorted(face))))
        if len(a&b)==2:
            assert tuple(sorted(a&b)) in edges(faces)
            shared_edge_degrees[m]=(tuple(sorted(degree[v] for v in a&b)),
                                   tuple(sorted(degree[v] for v in a^b)))
        elif len(a&b)==1:
            one_common_corner.append(m)
        if a&b:cross_counts['touch']+=1;continue
        count=sum((v in a and w in b) or (v in b and w in a) for v,w in edges(faces))
        disjoint_by_count.setdefault(count,[]).append(m)
        cross_counts[count]+=1
        if count>=3:selected.append(m)
        if count==0:separated.append(m)
    assert cross_counts=={'touch':5,0:1,1:4,2:3,3:1} and selected==[620] and separated==[593]
    assert five=={0:8,1:5,2:1} and double==[567]
    assert triangles_with_three_simple_corners==[(562,(4,5,6))]
    assert triangles_without_simple_corners==[(530,(6,7,9))]
    assert shared_edge_degrees=={406:((3,5),(3,4)),522:((4,5),(3,3)),530:((4,4),(3,4))}
    assert one_common_corner==[565,626]
    assert disjoint_by_count=={0:[593],1:[557,558,562,622],2:[567,592,623],3:[620]}
    faces=maps[620]
    prism=[(0,1,2),(3,4,5),(0,1,4,3),(2,0,3,5),(1,2,5,4)]
    seam=prism.pop();new=(6,7,8,9)
    cube=[new,*[(seam[i],seam[(i+1)%4],new[(i+1)%4],new[i]) for i in range(4)]]
    order=(0,7,6,1,8,9,3,2,5,4)
    assert {cycle(order[i] for i in f) for f in prism+cube}=={cycle(f) for f in faces}
    print('14 layouts with two triangular and seven quadrilateral faces. Five have meeting triangles.')
    print('Disjoint triangle pairs joined by 0, 1, 2, 3 edges:',*[cross_counts[k] for k in range(4)])
    print('Only layout 593 has no edge joining the disjoint triangles.')
    print('Only layout 620 has three joining edges. Its face cycles equal the glued prism and cube.')
    print('Layouts with zero, one, and two degree-five corners:',*[five[k] for k in range(3)])
    print('Only layout 567 has two degree-five corners.')
    print('Only layout 562 has a triangular face with all three corners of degree three.')
    print('Only layout 530 has a triangular face with all three corners of degree four or more.')
    print('Three layouts have triangles sharing an edge. Only 522 has degree three at both unshared corners.')
    print('Triangles share an edge on precisely 406, 522 and 530; they meet in just one corner on 565 and 626.')
    remaining=set(disjoint_by_count[1]+disjoint_by_count[2])-{557,558,562,567,623}
    assert remaining=={592,622}
    for m in remaining:
        f=maps[m]
        es={tuple(sorted((u,v))) for face in f for u,v in zip(face,face[1:]+face[:1])}
        d=Counter(v for edge in es for v in edge)
        assert Counter(d.values())=={3:6,4:4}
        a,b=[face for face in f if len(face)==3]
        assert any(d[u]==d[v]==4 and tuple(sorted((u,v))) in es for u in a for v in b)
    print('At the penultimate stage, two layouts remained: 592 has two joining edges and 622 has one. Each has six three-edge corners and four four-edge corners, with a joining edge between two four-edge corners.')

    atlas_class={m for m,f in enumerate(maps) if Counter(map(len,f))=={3:2,4:7}}
    excluded={406,522,530,557,558,562,565,567,592,593,620,622,623,626}
    assert atlas_class==excluded
    print('The fourteen verified exclusions exhaust the atlas class with two triangular faces and seven quadrilateral faces.')


if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions.')
    check(json.loads(Path(sys.argv[1]).read_bytes())['maps'])
