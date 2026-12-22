"""Exact checks for the minimum squared norm of a twisted correlation."""
from itertools import product
from math import gcd, lcm

letters = (1, -1, 2, -2, 3, -3, 4, -4)
table = ((1, 2, 3, 4), (2, -1, 4, -3), (3, -4, -1, 2), (4, 3, -2, -1))


def mul(a, b):
    return table[abs(a)-1][abs(b)-1] * (1 if a*b > 0 else -1)


def star(a):
    return a if abs(a) == 1 else -a


def power(u, q):
    return (1, u, -1, -u)[q % 4]


def norm2(a, m, n, u, t, y):
    coords = [0]*4
    for r in range(m):
        q, z = divmod(r+t, m)
        for x in range(n):
            b = mul(a[r*n+x], star(mul(a[z*n+(x+y)%n], power(u, q))))
            coords[abs(b)-1] += 1 if b > 0 else -1
    return sum(c*c for c in coords)


def target(m, n, t):
    return 1 if m*n % 2 else 2*((t*n) % 2)


def witness(m, n, u, t, y):
    length = lcm(m//gcd(m, t), n//gcd(n, y))
    g = m*n//length
    p = power(u, -length*t//m)
    a = [None]*(m*n)
    cycle = 0
    for start in range(m*n):
        if a[start] is not None:
            continue
        if cycle == g-1 and g % 2:
            pairs = (length-1)//2
            v = (-1)**pairs * p
            edges = [1, -1]*pairs
            if length % 2:
                edges.append(v)
            elif abs(v) == 1:
                edges.extend([2, -2] if v == 1 else [1, -1])
            else:
                edges.extend([1, v])
        else:
            if length % 2:
                edges = [2, 3, mul(-4, p)] + [1]*(length-3)
            else:
                edges = [p] + [1]*(length-1)
            if cycle % 2:
                edges = [-x for x in edges]
                if length % 2:
                    edges[0], edges[1] = edges[1], edges[0]
        a[start] = 1
        i = start
        for c in edges:
            r, x = divmod(i, n)
            q, z = divmod(r+t, m)
            j = z*n + (x+y)%n
            v = mul(mul(star(c), a[i]), power(u, -q))
            assert a[j] is None or a[j] == v
            a[j] = v
            i = j
        assert i == start
        cycle += 1
    assert cycle == g
    return a


def exhaustive():
    count = 0
    for m in range(1, 6):
        for n in range(1, 5//m+1):
            for u, t, y in product(letters[2:], range(m), range(n)):
                if t or y:
                    values = (norm2(a, m, n, u, t, y)
                              for a in product(letters, repeat=m*n))
                    assert min(values) == target(m, n, t)
                    count += 8**(m*n)
    print(count, "direct correlations, all minima agree")


def constructive():
    count = 0
    for m in range(1, 65):
        for n in range(1, 64//m+1):
            for u, t, y in product(letters[2:], range(-2*m, 2*m), range(n)):
                if t % m or y:
                    a = witness(m, n, u, t, y)
                    assert norm2(a, m, n, u, t, y) == target(m, n, t)
                    count += 1
    print(count, "constructed arrays attain the predicted minima")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable Python assertions.")
    exhaustive()
    constructive()
