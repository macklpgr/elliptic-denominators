"""Finite consistency checks for local counts, fixed lines and order inversion."""
from fractions import Fraction
from itertools import product
from math import gcd

def primes(limit):
    return [p for p in range(2,limit+1) if all(p % q for q in range(2,int(p**.5)+1))]

def local():
    samples=0
    for ell, depth in [(2,1),(2,2),(2,3),(3,1),(3,2),(5,1),(7,1),(11,1)]:
        m=ell**depth
        total=plus=minus=0
        for a,b,c,d in product(range(m),repeat=4):
            if (a*d-b*c)%ell:
                total+=1
                plus+=((1+a)*(1+d)-b*c)%m==0
                minus+=((1-a)*(1-d)-b*c)%m==0
        assert total==m**4*(1-Fraction(1,ell))*(1-Fraction(1,ell**2))
        assert plus==minus
        if depth==1:
            assert plus*(ell-1)+(ell**2-ell)==total
        assert plus*m*m <= (ell+1)*m**4*m//ell
        samples+=total
    return samples

def fixed_lines():
    for ell in [5,13,17]:
        i=next(u for u in range(ell) if (u*u+1)%ell==0)
        chosen={(a,b) for a,b in product(range(ell),repeat=2) if (a or b)
                and ((b-i*a)%ell==0 or (b+i*a)%ell==0)}
        assert len(chosen)==2*(ell-1)
        assert all((a,-b%ell) in chosen for a,b in chosen)
        assert all((a*u%ell,b*u%ell) in chosen for a,b in chosen for u in range(1,ell))
    share=1-Fraction(4,6)*Fraction(12,14)*Fraction(16,18)
    assert share==Fraction(31,63)
    return share

def elliptic():
    # E: y^2 = x^3 - 2x, P=(2,2). The two CM lines in E[5] are
    # the eigenspaces of [i] with eigenvalues 2,3 modulo 5.
    counts=[0]*3
    for p in primes(1200):
        if p<=5: continue
        def add(P,Q):
            if P is None: return Q
            if Q is None: return P
            x,y=P
            u,v=Q
            if x==u and (y+v)%p==0: return None
            m=(3*x*x-2)*pow(2*y,-1,p) if P==Q else (v-y)*pow(u-x,-1,p)
            z=(m*m-x-u)%p
            return z,(m*(x-z)-y)%p
        chain=[None,(2,2)]
        while chain[-1] is not None:
            chain.append(add(chain[-1],chain[1]))
            assert len(chain)<=4*p+1
        m=len(chain)-1
        counts[0]+=1
        if m%5: continue
        counts[1]+=1
        i=next((a for a in range(p) if (a*a+1)%p==0),None)
        def selected(k):
            Q=chain[k%m]
            if m//gcd(k,m)!=5: return False
            x,y=Q
            return any((-x%p)==u and (v*v+y*y)%p==0
                       for u,v in (chain[2*k%m],chain[3*k%m]))
        if selected(m//5):
            assert i is not None and p%4==1
            counts[2]+=1
        for k in range(1,2*m+1):
            r=m//5
            assert selected(k)==(k%r==0 and gcd(k//r,5)==1 and selected(r))
    assert all(counts)
    return counts

if __name__=='__main__':
    print('Invertible matrices tested:',local())
    print('Predicted selected proportion for D=1105:',fixed_lines())
    print('Primes tested, order divisible by five, selected:',elliptic())

def primitive_vectors():
    """A fixed primitive vector gives phi(d) generators. Also check Burnside."""
    total=0
    for m in [2,3,4,5,6,8,9,10,12]:
        primitive=[(x,y) for x,y in product(range(m),repeat=2) if gcd(x,y,m)==1]
        phi=sum(gcd(i,m)==1 for i in range(m))
        fixed=matrices=0
        for a,b,c,d in product(range(m),repeat=4):
            if gcd(a*d-b*c,m)!=1:
                continue
            f=sum(((a-1)*x+b*y)%m==0 and (c*x+(d-1)*y)%m==0 for x,y in primitive)
            assert f%phi==0
            if f:
                assert f>=phi
            fixed+=f
            matrices+=1
        assert fixed==matrices
        total+=matrices
    return total

def divisor_ranges(limit):
    """Check the endpoints of both divisor ranges using only integer arithmetic."""
    largest=[1]*(limit+1)
    divisors=[[] for i in range(limit+1)]
    for d in range(2,limit+1):
        prime=largest[d]==1
        for k in range(d,limit+1,d):
            if prime:
                largest[k]=d
            divisors[k].append(d)
    for n in range(2,limit+1):
        p=largest[n]
        if p**5<=n**4:
            assert any(n**2<=d**5<=n**4 for d in divisors[n])
        t=2
        while t**4<=n and p*t<=n:
            assert any(t<=d and d*d<=n for d in divisors[n])
            t+=1
    return limit-1

if __name__=='__main__':
    print('Matrices in the primitive-vector test:', primitive_vectors())
    print('Integers in the divisor-range test:', divisor_ranges(30000))
