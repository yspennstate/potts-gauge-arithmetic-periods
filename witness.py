"""Two finite cubical examples for the cyclic Potts gauge expansion.

Pure Python, no external packages. Rows are oriented facets. All coordinates have been translated to nonnegative
values. The smaller example is in table order.
"""
from itertools import combinations
from fractions import Fraction

def facets(cell):
    base, axes = cell
    for n,i in enumerate(axes):
        lower = axes[:n] + axes[n+1:]
        upper = tuple(x + int(h == i) for h,x in enumerate(base))
        yield (base, lower), -(-1)**n
        yield (upper, lower), (-1)**n

def attach(c,t,vertical=False):
    b,a = c
    return (b+(t,), a+((len(b),) if vertical else ()))

def example():
    a = ((0,0,1),(0,1))
    b = ((0,0,1),(1,2))
    c = ((0,0,1),(0,2))
    e = ((0,0,0),(0,1))
    moving = [a,b,c,a]
    cells = set()
    cube = {f for f,_ in facets(((0,0,1),(0,1,2)))}
    stationary = {f for f,_ in facets(((0,0,0),(0,1,2)))} - {a,e}
    for t in (0,4):
        cells.update(attach(f,t) for f in stationary)
    for t,face in enumerate(moving):
        for square in (face,e):
            cells.update(attach(f,t,True) for f,_ in facets(square))
        if t:
            cells.update(attach(f,t) for f in cube - {moving[t-1],face})
    return sorted(cells)

def boundary(cells):
    columns = [dict(facets(c)) for c in cells]
    rows = sorted(set().union(*(col.keys() for col in columns)))
    return [[col.get(r,0) for col in columns] for r in rows]

def rank(mat,p=0):
    a = [r[:] if p else list(map(Fraction,r)) for r in mat]
    height = 0
    for i in range(len(a[0])):
        pivot = next((t for t in range(height,len(a)) if a[t][i]),None)
        if pivot is None: continue
        a[height],a[pivot] = a[pivot],a[height]
        row = a[height]
        inv = pow(row[i],-1,p) if p else 1/row[i]
        for t in range(height+1,len(a)):
            if a[t][i]:
                c = inv*a[t][i]
                a[t] = [((x-c*y)%p if p else x-c*y) for x,y in zip(a[t],row)]
        height += 1
    return height

def signed_component_test(m):
    """Unit pivots on a spanning tree reduce each leftover row to 0 or +/-2."""
    graph = [[] for _ in m[0]]
    for row in m:
        (i,x),(j,y) = [(i,x) for i,x in enumerate(row) if x]
        assert abs(x)==abs(y)==1
        graph[i].append((j,-x*y))
        graph[j].append((i,-x*y))
    signs = {0:1}
    stack = [0]
    twist = False
    while stack:
        i = stack.pop()
        for j,r in graph[i]:
            if j not in signs:
                signs[j] = signs[i]*r
                stack.append(j)
            elif signs[j]!=signs[i]*r:
                twist = True
    return len(signs),twist

def small_example():
    # Axis pairs, then lower corners in exactly the order in the paper.
    blocks = [
        ('12','0001 0011 0110 0111 1001 1011 1101 1110'),
        ('13','0001 0100 1001 1201'),
        ('14','0100 0210 1110 1210'),
        ('23','0001 1101 2001 2101'),
        ('24','0110 2110'),
        ('34','0100 1100'),
    ]
    return [(tuple(map(int,b)),tuple(int(a)-1 for a in axes))
            for axes,bases in blocks for b in bases.split()]

def small_test():
    assert __debug__, 'run without -O'
    faces = small_example()
    assert len(set(faces))==24
    m = boundary(faces)
    assert len(m)==48 and signed_component_test(m)==(24,True)
    ranks = [rank(m,p) for p in [0,2,3,5,7]]
    assert ranks==[24,23,24,24,24]
    cycle = [3,21,4,18,24,10,3]
    ratios = []
    for i,j in zip(cycle,cycle[1:]):
        (ratio,) = [-row[i-1]*row[j-1] for row in m if row[i-1]*row[j-1]]
        ratios.append(ratio)
    assert ratios==[1,-1,1,-1,-1,1]
    for k in range(len(faces)):
        assert rank([r[:k]+r[k+1:] for r in m],2)==23
    print('faces',len(faces),'edges',len(m),'ranks Q,2,3,5,7',ranks)
    print('cycle',cycle,'sign ratios',ratios)
    print('Connected twisted signed incidence. Smith diagonal 1 x 23, 2.')
    print('Every single deletion gives full column rank over F2.')
    print('Order upper bound for parity',4*ranks[0]-2*len(faces))
    print('Checking the supplementary 52-square construction.')

if __name__ == '__main__':
    small_test()
    faces = example()
    m = boundary(faces)
    print('faces',len(faces),'edges',len(m))
    ranks = [rank(m,p) for p in [0,2,3,5,7]]
    print('ranks Q,2,3,5,7',ranks)
    assert len(faces)==52 and len(m)==104
    assert ranks == [52,51,52,52,52]
    assert signed_component_test(m)==(52,True)
    for removed in range(len(faces)):
        assert rank([r[:removed]+r[removed+1:] for r in m],2)==51
    print('Connected twisted signed incidence. Smith diagonal 1 x 51, 2.')
    print('Every single deletion gives full column rank over F2.')
