"""Independent exact rational target oracle and continuous bounds."""
from fractions import Fraction as F
from functools import lru_cache
from math import floor,ceil
D=2**72
def outward(l,u):
    return F(floor(l*D),D),F(ceil(u*D),D)
@lru_cache(None)
def oracle(n,z):
    z=F(z);x=1+z/2
    assert -1<=z<=1
    if n=="reciprocal":return 1/x,1/x
    if n in ("sqrt","invsqrt"):
        # Binary search on integer numerator, independent of integer-sqrt library.
        a,b=0,2*D
        while b-a>1:
            m=(a+b)//2
            if m*m*x.denominator<=x.numerator*D*D:a=m
            else:b=m
        l,u=F(a,D),F(b,D)
        return (l,u) if n=="sqrt" else outward(1/u,1/l)
    if n=="log":
        # log(x)=2 atanh((x-1)/(x+1)), positive-tail magnitude.
        q=(x-1)/(x+1);v=abs(q);w=2*sum((v**(2*j+1)/ (2*j+1) for j in range(32)),F(0))
        t=2*v**65/(65*(1-v*v))
        return outward(w,w+t) if q>=0 else outward(-w-t,-w)
    assert n=="exp"
    # Positive Taylor series at |z|/4, then fourth power and reciprocal if needed.
    q=abs(z)/4;term=w=F(1)
    for k in range(1,29):term*=q/k;w+=term
    t=term*q/29/(1-q/30)
    l,u=w**4,(w+t)**4
    return outward(l,u) if z>=0 else outward(1/u,1/l)
def mul(a,b):
    p=[i*j for i in a for j in b]
    return min(p),max(p)
def interval_poly(c,a,b):
    v=(F(0),F(0))
    for x in reversed(c):
        lo,hi=mul(v,(a,b));v=(lo+x,hi+x)
    return v
def val(c,z):
    v=F(0)
    for a in reversed(c):v=v*z+a
    return v
def f2(n,z):
    x=1+z/2
    if n=="exp":return oracle(n,z)
    if n=="reciprocal":return 1/(2*x**3),1/(2*x**3)
    if n=="log":return -1/(4*x*x),-1/(4*x*x)
    l,u=oracle("sqrt",z)
    if n=="sqrt":return -1/(16*x*l),-1/(16*x*u)
    assert n=="invsqrt"
    return 3/(16*x*x*u),3/(16*x*x*l)
def certify(n,c,N=1024):
    z=[F(2*j,N)-1 for j in range(N+1)]
    E=[];lower=F(0);upper=F(0)
    second=[j*(j-1)*c[j] for j in range(2,len(c))]
    for x in z:
        l,u=oracle(n,x);p=val(c,x)
        E.append(max(abs(p-l),abs(p-u)))
        lower=max(lower,l-p,p-u)
    for j,(a,b) in enumerate(zip(z,z[1:])):
        pl,pu=interval_poly(second,a,b)
        al,au=f2(n,a);bl,bu=f2(n,b)
        M=max(abs(pl-max(au,bu)),abs(pu-min(al,bl)))
        upper=max(upper,max(E[j],E[j+1])+M*(b-a)**2/8)
    return lower,upper
