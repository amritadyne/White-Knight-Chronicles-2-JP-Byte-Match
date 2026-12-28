"""ixp.py ADDR FILE [FLAGS]: rewrite subscripts a[i] as ix_(a, i) (pointer stepped by +=), every subset up to 3 then all."""
from hv1 import *; import itertools
H='template <class T_> static inline T_& ix_(T_* p, int i) { p += i; return *p; } template <class T_> static inline T_& ixl_(T_* p, long i) { T_* q = p; q += i; return *q; }\n'
def sites(b):
  R=[]; k0=b.index('#include "wkc2.h"')
  for m in re.finditer(r'((?:\b\w+(?:->|\.))*\b\w+)\[',b[k0:]):
    st=k0+m.start(1); br=k0+m.end()-1; d=0; k=br
    while True:
      if b[k]=='[': d+=1
      elif b[k]==']':
        d-=1
        if d==0: break
      k+=1
    idx=b[br+1:k]
    pre=b[max(0,st-14):st]
    if re.fullmatch(r'\s*(\d+|0x\w+)?\s*',idx) or re.search(r'(\w|\*|>|,)\s$',pre) and not re.search(r'(return|=|\+|-|\*|\(|<|&|,|else)\s$',pre): continue
    if m[1] in('mk',): continue
    R.append((st,k+1,m[1],idx))
  return R
def app(b,P,f='ix_'):
  for s,e,a,i in sorted(P,reverse=True): b=b[:s]+'%s(%s, %s)'%(f,a,i)+b[e:]
  j=b.index('\n',b.index('#include "wkc2.h"'))+1; return b[:j]+H+b[j:]
def run(a,b,top=3):
  init(a,b); X=sites(b); J=[(b,'0')]
  C=[c for r in (1,2,3) for c in itertools.combinations(range(len(X)),r)][:300]
  if len(X)>3: C.append(tuple(range(len(X))))
  for c in C:
    if any(X[p][0]<=X[q][0]<X[p][1] and p!=q for p in c for q in c): continue
    for f in ('ix_','ixl_'): J.append((app(b,[X[k] for k in c],f),(f,)+tuple(X[k][2] for k in c)))
  R=ev(J,out='hp/ixp_%s'%a,top=0); r0=(R[0][1],R[0][0]); i=min(range(len(R)),key=lambda i:(R[i][1],R[i][0])); print(a,r0,'->',(R[i][1],R[i][0]),J[i][1],len(X)); return R[i][1]
if __name__=='__main__':
  if len(sys.argv)>3: gmk.FL[:]=sys.argv[3].split()
  run(sys.argv[1],open(sys.argv[2]).read())
