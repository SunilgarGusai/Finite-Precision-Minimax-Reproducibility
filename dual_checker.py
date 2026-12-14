from fractions import Fraction as F
from math import ceil,floor
from rational_oracle import oracle
def construct(n,d,b,T):
    # Independently derive coefficients of each Lagrange cardinal polynomial.
    zs=[F(2*i,d)-1 for i in range(d+1)]
    a=[F(0)]*(d+1);c=a[:]
    for x in zs:
        p=[F(1)];den=F(1)
        for y in zs:
            if y==x:continue
            den*=x-y
            q=[F(0)]*(len(p)+1)
            for j,v in enumerate(p):q[j]-=y*v;q[j+1]+=v
            p=q
        l,u=oracle(n,x)
        for j,v in enumerate(p):
            w=v/den*2**b
            a[j]+=min(w*(l-T),w*(u+T));c[j]+=max(w*(l-T),w*(u+T))
    B=[(ceil(l),floor(u)) for l,u in zip(a,c)]
    A=[]
    for k in range(-128,129):
        z=F(k,128);l,u=oracle(n,z);q=z.denominator**d
        w=tuple(z**j for j in range(d+1))
        L=ceil((l-T)*2**b*q);H=floor((u+T)*2**b*q)
        A.extend([(w,F(H,q)),(tuple(-v for v in w),F(-L,q))])
    return B,A

def check(B,A,tree):
    stack=[B];dual=0
    for rec in tree:
        assert stack
        B=stack.pop();kind,*arg=rec
        if kind=="empty":
            assert any(l>u for l,u in B)
        elif kind=="split":
            j,m=arg;assert isinstance(j,int) and 0<=j<len(B) and isinstance(m,int)
            l,u=B[j];assert l<=m<u
            L=B[:];U=B[:];L[j]=(l,m);U[j]=(m+1,u);stack.extend([U,L])
        elif kind=="dual":
            w=arg[0];assert w
            assert all(isinstance(i,int) and 0<=i<len(A) and isinstance(c,int) and c>0 for i,c in w)
            # Compute lower bound of the entire weighted residual directly.
            v=[sum(c*A[i][0][j] for i,c in w) for j in range(len(B))]
            h=sum(c*A[i][1] for i,c in w)
            assert sum(vj*(l if vj>=0 else u) for vj,(l,u) in zip(v,B))>h
            dual+=1
        else:
            assert kind=="leaf" and all(l==u for l,u in B)
            i=arg[0];assert isinstance(i,int) and 0<=2*i+1<len(A)
            assert any(sum(v*l for v,(l,u) in zip(w,B))>h for w,h in A[2*i:2*i+2])
    assert not stack
    return dual
