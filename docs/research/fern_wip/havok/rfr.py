"""rfr.py ADDR FILE [SECS] [FLAGS]: toggle every local initialised from an lvalue between a value and a const& (all subsets up to 3, then climb)."""
from hv1 import *; import itertools,time
RX=re.compile(r'(?<![\w<(])(const )?(V4|hkV|int|float|u32|s32|u16|u8|[A-Z]\w*\s*\*(?: const)?) (&?)\s*(\w+) = ((?:\(?[*&]*[A-Za-z_]\w*\)?(?:(?:->|\.)\w+|\[\w+\])*))(?=[;,])')
RP=re.compile(r'(?<![\w<])(const )?(V4|hkV) (&?)(\w+)(?=[,)])')
def main(a,b,secs):
  init(a,b); k0=b.index('#include "wkc2.h"')
  st=[]
  for m in RX.finditer(b,k0):
    if re.fullmatch(r'\d+',m[5]) or m[5] in('ZERO',): continue
    st.append((m.start(),m.end(),('const %s %s = %s' if m[3] else 'const %s& %s = %s')%(m[2],m[4],m[5]),m[4]))
  for m in RP.finditer(b,k0): st.append((m.start(),m.end(),('const %s %s' if m[3] else 'const %s& %s')%(m[2],m[4]),'p:'+m[4]))
  def app(c):
    t=b
    for k in sorted(c,reverse=True): s,e,x,_=st[k]; t=t[:s]+x+t[e:]
    return t
  n=len(st); C=[()]+[c for r in (1,2,3) for c in itertools.combinations(range(n),r)]; t0=time.time(); best=None
  for i in range(0,len(C),120):
    if time.time()-t0>secs: break
    J=[(app(c),c) for c in C[i:i+120]]; R=ev(J,out='hp/rfr_t_%s'%a,top=0)
    for (s,c),r in zip(J,R):
      q=(r[1],r[0])
      if i==0 and c==(): print('start',q,n,'sites')
      if best is None or q<best[0]: best=(q,c); open(S+'/hp/rfr_%s.cpp'%a,'w').write(s); print(q,[st[k][3] for k in c])
  print(a,'end',best[0])
if __name__=='__main__':
  if len(sys.argv)>4: gmk.FL[:]=sys.argv[4].split()
  main(sys.argv[1],open(sys.argv[2]).read(),float(sys.argv[3]) if len(sys.argv)>3 else 60)
