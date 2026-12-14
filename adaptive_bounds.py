from fractions import Fraction as F
import heapq
from rational_oracle import oracle,interval_poly,val,f2
def adaptive(n,c,cap=4096,tol=F(1,1000000)):
 cache={};lower=F(0);heap=[];second=[j*(j-1)*c[j] for j in range(2,len(c))]
 def point(z):
  nonlocal lower
  if z not in cache:
   l,u=oracle(n,z);v=val(c,z);cache[z]=max(abs(v-l),abs(v-u));lower=max(lower,l-v,v-u)
  return cache[z]
 def cell(a,b):
  pl,pu=interval_poly(second,a,b);al,au=f2(n,a);bl,bu=f2(n,b)
  M=max(abs(pl-max(au,bu)),abs(pu-min(al,bl)))
  U=max(point(a),point(b))+M*(b-a)**2/8
  heapq.heappush(heap,(-U,a,b))
 for j in range(32):cell(F(j,16)-1,F(j+1,16)-1)
 while len(heap)<cap and -heap[0][0]>lower*(1+tol):
  _,a,b=heapq.heappop(heap);mid=(a+b)/2;cell(a,mid);cell(mid,b)
 return lower,-heap[0][0],len(cache)
