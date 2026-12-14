from pathlib import Path
from fractions import Fraction as F
import sys,gzip,json
from math import floor,ceil
r=Path(__file__).resolve().parent
p=r/"data"
from dual_checker import construct,check
from rational_oracle import oracle
nodes=dual=count=0
for name in ("dense_proofs.json.gz","tight_proofs.json.gz"):
 with gzip.open(p/name,"rt") as f:ps=json.load(f)
 for a in ps:
  n,d,b=a["case"];T=F(a["T"]);B,_=construct(n,d,b,T);A=[]
  for j in range(-256,257):
   z=F(j,256);l,u=oracle(n,z);q=z.denominator**d;w=tuple(z**i for i in range(d+1))
   A.extend([(w,F(floor((u+T)*2**b*q),q)),(tuple(-v for v in w),F(-ceil((l-T)*2**b*q),q))])
  dual+=check(B,A,a["tree"]);nodes+=len(a["tree"]);count+=1
  try:check(B,A,a["tree"][:-1])
  except AssertionError:pass
  else:raise AssertionError("truncated accepted")
assert (count,nodes,dual)==(6,86,46)
# execute adaptive certification definitions without repeating numerical optimization
from adaptive_bounds import adaptive
N=0
for e in json.loads((r/"data/adaptive_bounds.json").read_text()):
 for c in e["candidates"]:
  lo,up,k=adaptive(e["function"],list(map(F,c["coefficients"])))
  assert (str(lo),str(up),k)==(c["lower"],c["upper"],c["points"])
  N+=1
assert N==89
print("PASS",count,nodes,dual,N,flush=True)
