import os,sys; S=os.environ['S']; sys.path.insert(0,S); import n630,mkpad; from n630 import *
from concurrent.futures import ThreadPoolExecutor
LP={'a':"for (n = 0; Z <= p[n] && *(p + n) <= Q; ++n) ;",'b':"const E* q = p; for (n = 0; Z <= *q && p[n] <= Q; ++q) ++n;",'c':"const E* q = p; for (n = 0; Z <= p[n] && *q <= Q; ++q) ++n;",'d':"const E* q = p; for (n = 0; Z <= *q && *q <= (int)Q + (int)n * 0; ++q) ++n;",
'e':"for (n = 0; !(p[n] < Z) && !(Q < p[n]); ++n) ;",'f':"const E* q = p; for (n = 0; *q >= Z; ++q) { if (*q > Q) break; ++n; }",'g':"n = 0; for (E c; c = p[n], Z <= c && c <= Q; ) ++n;",'h':"const E* q = p; for (n = 0; Z <= *q; ++q, ++n) { if (*q <= Q) continue; break; }",'i':"const E* q = p; n = 0; if (Z <= *q) if (*q <= Q) do { ++n; ++q; if (*q < Z) break; } while (*q <= Q);"}
TD='  ~Bs() { T::tidy(this, true, 0); }'
assert H2.count(TD)==1
DT={'0':H2,'i':H2.replace(TD,'  __attribute__((always_inline)) ~Bs() { tidy(true); }'),'j':H2.replace(TD,'  ~Bs() { tidy(true); }')}
def pad(t,n): 
  i=t.index('struct Mb '); t=t[:i]+mkpad.pad(0,0)+'static inline __attribute__((always_inline)) void pad_(u32 x) { %s }\n'%mkpad.stm(n)+t[i:]
  return t.replace('const {\n  bool','const {\n  pad_((u32)io); bool')
def mb(l,nt,dt,p='2',c='0'):
  nd='bool neg;' if p in '23' else 'bool neg = false;'
  body=nd+' '+PT[p]+' '+nt+' n; '+LP[l]+' '+{'0':'Bs<E> s(p, n);','1':'Bs<E> s; s.assignz(p, n);'}[c]+' if (n == 0) s.appendi(1, Z); return putm(d, i, io, fill, neg, s);'
  return mk('01055770','char','0104f854','const Bs<E>& v',re.sub(r'\bZ\b',"'0'",re.sub(r'\bQ\b',"'9'",re.sub(r'\bM\b',"'-'",body))),DT[dt])
a='01055770'
if __name__=='__main__':
  J=[]
  for l in LP:
    for nt in ('u32','__SIZE_TYPE__'):
      for p in '02':
        t,sy=mb(l,nt,'0',p); J.append((t,l+nt[0]+p))
  r=shape(a,sy,J,['-O2']); print([x[:2] for x in r][:20]); open(S+'/mp_%s.cpp'%a,'w').write(J[r[0][2]][0])
