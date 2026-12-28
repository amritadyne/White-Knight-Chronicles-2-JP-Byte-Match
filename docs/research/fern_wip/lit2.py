"""lit2.py ADDR FILE [FLAGS]: extern vector constants of a draft -> literals returned by inline functions (mode 0) or static const (mode 1), every subset.
Values of names holding an address (g_0120e230, asm("lbl_01211680")) are read from the original when they are masks or simple numbers."""
from hv1 import *; import itertools,struct
from classgen import Original
VAL={'pa':'{4,5,6,7,8,9,10,11,0,1,2,3,12,13,14,15}','pb':'{8,9,10,11,0,1,2,3,4,5,6,7,12,13,14,15}','sg':'{0x80000000,0x80000000,0x80000000,0x80000000}'}
_o=[]
def val(ty,n,ad,dflt):
  if ad is None: return VAL.get(n) or dflt
  if not _o: _o.append(Original())
  d=_o[0].read(ad,16)
  if ty=='B4': return '{%s}'%','.join(str(c) for c in d)
  w=struct.unpack('>4I',d)
  if ty=='V4':
    f=struct.unpack('>4f',d); return '{%s}'%','.join((repr(x)+'f') for x in f)
  return '{%s}'%','.join('0x%08x'%x for x in w)
def main(a,b,quiet=0):
  if '#include "wkc2.h"' not in b: b='#include "wkc2.h"\n'+b
  init(a,b); D=[]
  TY=r'(?:V4|U4|B4|I4|vector unsigned char|vector unsigned int|vector float)'
  for m in re.finditer(r'extern (?:const )?(%s) ([^;\[]+);'%TY,b):
    t={'vector unsigned char':'B4','vector unsigned int':'U4','vector float':'V4'}.get(m[1],m[1]); L=[]
    for q in re.split(r',(?![^(]*\))',m[2]):
      k=re.match(r'\s*(\w+)(?:\s*__asm__\s*\("(\w+)"\))?',q)
      h=re.search(r'_([0-9a-f]{8})$',k[2] or k[1]); L.append((k[1],int(h[1],16) if h else None,q.strip()))
    D.append((m.span(),m[1],t,L))
  used=[(i,j) for i,x in enumerate(D) for j,y in enumerate(x[3]) if len(re.findall(r'\b%s\b'%y[0],b))>1]
  def cv(sub,mode):
    o=[];p=0;ren=[]
    for i,(sp,T,t,L) in enumerate(D):
      o.append(b[p:sp[0]]); p=sp[1]; keep=[y[2] for j,y in enumerate(L) if (i,j) not in sub]
      if keep: o.append('extern const %s %s; '%(T,', '.join(keep)))
      for j,y in enumerate(L):
        if (i,j) in sub:
          v=val(t,y[0],y[1],{'V4':'{%d.5f,2,3,4}','U4':'{%d,2,3,4}','I4':'{%d,2,3,4}','B4':'{%d,1,2,3,4,5,6,7,8,9,10,11,12,13,14,17}'}[t]%(sum(map(ord,y[0]))%90+3))
          o.append('static inline %s %s_L() { const %s z = %s; return z; } '%(T,y[0],T,v) if mode==0 else 'static const %s %s_L = %s; '%(T,y[0],v)); ren.append(y[0])
    o.append(b[p:]); s=''.join(o)
    for n in ren: s=re.sub(r'\b%s\b'%n,n+('_L()' if mode==0 else '_L'),s)
    return s
  J=[(b,'0')]
  for r in range(1,len(used)+1):
    for sub in itertools.combinations(used,r):
      for mode in (0,1): J.append((cv(sub,mode),(mode,)+tuple(D[i][3][j][0] for i,j in sub)))
  J=J[:300]; R=ev(J,out='hp/lit_%s'%a,top=0); i=min(range(len(R)),key=lambda i:(R[i][1],R[i][0]))
  print('== %s %s -> %s %s'%(a,(R[0][1],R[0][0]),(R[i][1],R[i][0]),J[i][1])); return R
if __name__=='__main__':
  if len(sys.argv)>3: gmk.FL[:]=sys.argv[3].split()
  main(sys.argv[1],open(sys.argv[2]).read())
