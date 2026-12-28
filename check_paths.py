"""Finite checks of (2.3) and (3.1) using complete edge-state enumeration."""
from collections import Counter
from fractions import Fraction
from itertools import product


def check(b, depth):
    n = 2**b
    edges = [(i, (2*i+j) % n) for i in range(n) for j in range(2)]
    rows = [tuple(e for e, bit in zip(edges, bits) if bit)
            for bits in product((0, 1), repeat=len(edges))]
    r = [Fraction(1, 2**min(b, t)) for t in range(depth+1)]
    R = [Fraction(1)]
    for t in range(1, depth+1):
        R.append(r[t] + sum(R[u]*r[t-u-1] for u in range(t))/2)
    for start in range(n):
        states = Counter({tuple(int(i == start) for i in range(n)): 1})
        for t in range(1, depth+1):
            next_states = Counter()
            for x, weight in states.items():
                for row in rows:
                    y = [0]*n
                    for i, j in row:
                        y[j] += x[i]
                    next_states[tuple(y)] += weight
            states = next_states
            square = sum(c*sum(v*v for v in x) for x,c in states.items())
            assert Fraction(square, len(rows)**t) == R[t]
    # Expand the last j layers backwards with terminal marks replaced
    # by separate unit vectors. Their covariance is the identity.
    vectors = [tuple(int(i == j) for j in range(n)) for i in range(n)]
    states = Counter({tuple(vectors): 1})
    for t in range(1, depth+1):
        next_states = Counter()
        square = 0
        for x, weight in states.items():
            for row in rows:
                y = [[0]*n for _ in range(n)]
                for i, j in row:
                    for w in range(n):
                        y[i][w] += x[j][w]
                square += weight*sum((sum(z[w] for z in y)-sum(z[w] for z in x))**2
                                     for w in range(n))
                next_states[tuple(map(tuple,y))] += weight
        states = next_states
        assert Fraction(square, n*n*len(rows)**t) == R[t-1]/(2*n)
    print("b =", b, "depth =", depth, "R =", [str(v) for v in R])


if __name__ == "__main__":
    check(1, 5)
    check(2, 2)
