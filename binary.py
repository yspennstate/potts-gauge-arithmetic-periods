"""Unit cubical realization of cyclic homology torsion with logarithmic defect.

Usage: python -B binary.py              runs the sample suite
       python -B binary.py 7 13 19      checks specified orders
Python 3.10+, standard library. No symbolic algebra package required.
Coordinates are x,y,z,t and axes are numbered from zero.
"""
from collections import defaultdict, deque
from itertools import product
import sys
from witness import facets

# Rectangles use half-open ranges to enumerate unit squares.
A, B, C, D = [(x,x+1,1,2) for x in (-2,1,3,5)]
P = (0,7,0,3)

def flat(rect,z,t):
    a,b,c,d = rect
    return {((x,y,z,t),(0,1)) for x,y in product(range(a,b),range(c,d))}

def wall(rect,z,t,axis,end):
    """Extrude the four boundary sides in the z or t direction."""
    a,b,c,d = rect
    edges = [(x,y,0) for x in range(a,b) for y in (c,d)]
    edges += [(x,y,1) for y in range(c,d) for x in (a,b)]
    start = [z,t][axis-2]
    return {((x,y,u if axis==2 else z,u if axis==3 else t),(i,axis))
            for x,y,i in edges for u in range(min(start,end),max(start,end))}

def cubical(m,cap=True):
    """Return a list of unit squares. The uncapped version is a negative control."""
    if m<2:
        raise ValueError('m must be at least two')
    cells = set()
    def add(part):
        assert not (part & cells), 'overlapping sheets'
        cells.update(part)
    def route(t,paths):
        for parent in sorted({a for a,b,h in paths}):
            add(wall(parent,0,t,3,t+1))
        for source,target,h in paths:
            add(wall(source,0,t+1,2,h))
            add(wall(source,h,t+1,3,t+2))
            # The three-dimensional box has the smallest rectangle that
            # contains both square footprints. The holes lie on opposite ends.
            R = (min(source[0],target[0]),max(source[1],target[1]),1,2)
            add(flat(R,h,t+2)-flat(source,h,t+2))
            add(wall(R,h,t+2,3,t+3))
            add(flat(R,h,t+3)-flat(target,h,t+3))
            add(wall(target,h,t+3,3,t+4))
            add(wall(target,h,t+4,2,0))
            add(wall(target,0,t+4,3,t+5))

    route(0,[(A,A,1),(A,B,-1)])
    t = 5
    for digit in bin(m)[3:]:
        paths = [(A,A,2),(B,B,1),(B,C,-1)]
        if digit=='1':
            paths.append((A,D,-2))
        route(t,paths)
        assembly = flat(P,0,t+5)
        for _,target,_ in paths:
            if target!=A:
                assembly.difference_update(flat(target,0,t+5))
        add(assembly)
        add(wall(P,0,t+5,3,t+6))
        add(wall(A,0,t+5,3,t+7))
        add(flat(P,0,t+6)-flat(B,0,t+6))
        add(wall(B,0,t+6,3,t+7))
        t += 7
    if cap:
        add(flat(B,0,t))
    return sorted(cells)

def smith_tail(rows):
    """Integral diagonalization after sparse unit pivots. Return nonzero factors."""
    keys = sorted(set().union(*(r.keys() for r in rows)))
    a = [[r.get(c,0) for c in keys] for r in rows if r]
    answer = []
    while a and a[0]:
        candidates = ((abs(x),i,j) for i,row in enumerate(a) for j,x in enumerate(row) if x)
        best = min(candidates,default=None)
        if best is None:
            break
        _,i,j = best
        a[0],a[i] = a[i],a[0]
        for row in a:
            row[0],row[j] = row[j],row[0]
        if a[0][0]<0:
            a[0] = [-x for x in a[0]]
        pivot = a[0][0]
        # Reducing entries by the first row and column either produces a
        # smaller nonzero entry or clears the off-diagonal of both.
        for i in range(1,len(a)):
            q = a[i][0]//pivot
            a[i] = [x-q*y for x,y in zip(a[i],a[0])]
        for j in range(1,len(a[0])):
            q = a[0][j]//pivot
            for row in a:
                row[j] -= q*row[0]
        if any(a[0][1:]) or any(r[0] for r in a[1:]):
            continue
        bad = next((r for r in a[1:] if any(x%pivot for x in r[1:])),None)
        if bad is not None:
            a[0] = [x+y for x,y in zip(a[0],bad)]
            # A bad row introduces a nonzero residue in the pivot row.
            for j in range(1,len(a[0])):
                q = a[0][j]//pivot
                for row in a:
                    row[j] -= q*row[0]
            continue
        answer.append(pivot)
        a = [r[1:] for r in a[1:]]
    assert all(y%x==0 for x,y in zip(answer,answer[1:]))
    return answer

def smith(cells):
    """Eliminate unit pivots on sparse rows, preferring degree at most two."""
    ix,rows,cols = {},[],[set() for _ in cells]
    for j,c in enumerate(cells):
        for f,sign in facets(c):
            if f not in ix:
                ix[f] = len(rows)
                rows.append({})
            i = ix[f]
            assert j not in rows[i]
            rows[i][j] = sign
            cols[j].add(i)
    nrows = len(rows)
    queue = deque(i for i,r in enumerate(rows) if len(r)<=2)
    pivots = 0
    while True:
        while queue and (not rows[queue[0]] or len(rows[queue[0]])>2
                         or 1 not in map(abs,rows[queue[0]].values())):
            queue.popleft()
        if queue:
            i = queue.popleft()
        else:
            i = min((k for k,r in enumerate(rows) if 1 in map(abs,r.values())),
                    key=lambda k:len(rows[k]),default=None)
            if i is None:
                break
        row = rows[i]
        col = min((j for j,x in row.items() if abs(x)==1),key=lambda j:(len(cols[j]),j))
        unit = row[col]
        for t in tuple(cols[col]):
            if t==i:
                continue
            other = rows[t]
            q = other[col]*unit
            for j,v in row.items():
                value = other.get(j,0)-q*v
                if value:
                    other[j] = value
                    cols[j].add(t)
                else:
                    other.pop(j,None)
                    cols[j].discard(t)
            if other and len(other)<=2:
                queue.append(t)
        for j in row:
            cols[j].discard(i)
        rows[i] = {}
        pivots += 1
    leftover = [r for r in rows if r]
    tail = smith_tail(leftover)
    return nrows,pivots+len(tail),[x for x in tail if x>1]

def test():
    assert __debug__, 'run without -O'
    assert smith_tail([{0:2},{1:3}])==[1,6]
    assert smith_tail([{0:4,1:2},{0:6,1:8}])==[2,10]
    assert smith_tail([{0:3,1:-3},{0:6,1:-6}])==[3]
    values = list(map(int,sys.argv[1:])) or [2,3,4,5,6,7,8,13,16,31,37,98,257,2026]
    print('m squares edges rank defect nonunit_factors')
    for m in values:
        cells = cubical(m)
        edges,rank,nonunit = smith(cells)
        defect = 4*rank-2*len(cells)
        print(m,len(cells),edges,rank,defect,nonunit,flush=True)
        assert nonunit==[m]
        assert len(cells)==65+167*(m.bit_length()-1)+59*(m.bit_count()-1)
        assert rank==len(cells)
    for m in (2,3,6,13):
        assert not smith(cubical(m,False))[2]
    print('Four uncapped controls have torsion-free boundary cokernels.')

if __name__=='__main__':
    test()
