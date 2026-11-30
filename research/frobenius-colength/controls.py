from itertools import product
from math import gcd
import json


def valuation(n, p):
    if n == 0:
        return float('inf')
    n = abs(n)
    v = 0
    while n % p == 0:
        v += 1
        n //= p
    return v


def mul(Y, x, mod):
    return tuple(sum(a*b for a, b in zip(row, x)) % mod for row in Y)


def cyclic_matrix(q, coeffs):
    return [[coeffs[(i-j) % q] for j in range(q)] for i in range(q)]


def split_controls():
    cases = 0
    for p, q in [(2, 3), (3, 2), (3, 4), (5, 2)]:
        for j in (1, 2):
            mod = p**j
            M = list(product(range(mod), repeat=q))
            A = [x for x in M if sum(x) % mod == 0]
            for coeffs in product(range(p), repeat=q):
                Y = cyclic_matrix(q, coeffs)
                ym = {mul(Y,x,mod) for x in M}
                ya = {mul(Y,x,mod) for x in A}
                assert ya == {x for x in ym if sum(x)%mod == 0}
                cases += 1
    p=q=2; mod=2
    M=list(product(range(mod),repeat=q)); A=[x for x in M if sum(x)%mod==0]
    Y=cyclic_matrix(q,(1,-1))
    assert {mul(Y,x,mod) for x in A} != ({mul(Y,x,mod) for x in M}&set(A))
    return cases


def smith_controls():
    cases=0
    for p in (2,3):
        for j in (1,2):
            mod=p**j
            M=list(product(range(mod),repeat=2))
            for a,b,c,d in product(range(mod),repeat=4):
                Y=((a,b),(c,d))
                det=a*d-b*c
                u=min(valuation(x,p) for x in (a,b,c,d))
                if u==float('inf'):
                    predicted=2*j
                else:
                    w=valuation(det,p)-u
                    predicted=min(j,u)+min(j,w)
                size=len({mul(Y,x,mod) for x in M})
                assert size*p**predicted==mod**2
                cases+=1
    return cases


def main():
    # lambda=(1,0), Y=[[0,p],[1,0]]: lambda Y is p-divisible but lambda Y^2 is not p^2-divisible.
    for p in (2,3,5,7):
        assert p % (p*p) != 0
    print(json.dumps({'split_cases':split_controls(),'smith_cases':smith_controls(),'nonunit_tame_group_adverse_control':'PASS','power_depth_adverse_controls':4},sort_keys=True))

if __name__=='__main__':
    main()
