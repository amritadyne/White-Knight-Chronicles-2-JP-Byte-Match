from alt import *
import bat,itertools
def go(a,V):
  B=(999,)
  V=list(dict.fromkeys(V)); V=[re.sub(r'\nu32 f\(',lambda m:'\nvoid* f(',v).replace('u32 r = 0;','void* r = 0;').replace('r = e->m_0','r = (void*)e->m_0').replace('r = v;','r = (void*)v;') for v in V]; V=[re.sub(r' r = (q->m_8\[\S+\]\.m_0|\(q->m_8 \+ q->m_28\)\[0\]\.m_0)',r' r = (void*)\1',v) for v in V]
  for i in range(0,len(V),100):
    r,D=bat.score(a,V[i:i+100],fl=['-O2']); k=r.index(min(r))
    if r[k]<B[0]: B=(r[k],D[k],V[i+k])
  print(a,len(V),B[0]); bat.show(a,B[1],700); open(S+('/keep/hj_%s.cpp' if B[0] else '/gm/u2_%s.cpp')%a,'w').write(B[2])
h='#include "wkc2.h"\n'+open(S+'/u2/qa.h').read(); h=h.replace('struct Es','struct Es',1)
V=[]
for dn in ('u32 r = 0; *z = 0;','*z = 0; u32 r = 0;'):
 for n in ('u32 n = q->m_24 + 1; n %= q->m_0;','u32 n = (q->m_24 + 1) % q->m_0;','int n = (q->m_24 + 1) % q->m_0;'):
  for ed in ('Es* e = &q->m_8[n];','Es* e = q->m_8; e += n;','Es& e_ = q->m_8[n]; Es* e = &e_;'):
   for ord in (['*ix = n;','*z = q->m_12;'],['*z = q->m_12;','*ix = n;']):
    for tl in ('u32 v = e->m_0; r = v; *k = e->m_8; e->m_8 = 0;','r = e->m_0; *k = e->m_8; e->m_8 = 0;','u32 v = e->m_0; u8 c = e->m_8; *k = c; e->m_8 = 0; r = v;','u32 v = e->m_0; u8 c = e->m_8; r = v; *k = c; e->m_8 = 0;','u32 v = e->m_0; *k = e->m_8; e->m_8 = 0; r = v;','int c = e->m_8; r = e->m_0; *k = c; e->m_8 = 0;'):
     for pos in (0,1,2):
      L=list(ord); L.insert(pos,ed)
      V.append(h+'u32 f(Fq* q, u32* z, u8* k, u32* ix) { fn_0105af08(&q->m_32, 0); %s %s if (n != q->m_28) { %s } fn_0105af28(&q->m_32); return r; }\n// as ._Z1fP2FqPjPhS1_ 00b33ab4\n'%(dn,n,' '.join(L)+' '+tl))
go('00b33ab4',V)
V=[]
for c in ('if ((q->m_28 + 1) % q->m_0 != q->m_24)','u32 n = q->m_28 + 1; n %= q->m_0; if (n != q->m_24)','u32 n = (q->m_28 + 1) % q->m_0; if (q->m_24 != n)','u32 w = q->m_28; if ((w + 1) % q->m_0 != q->m_24)'):
  for A in ('*ix = q->m_28;','*ix = q->m_28; u32 w = *ix;'):
   for e1 in ('q->m_8[q->m_28]','q->m_8[w]','(q->m_8 + q->m_28)[0]'):
    if ' w ' in A and 'w' in c: continue
    if '[w]' in e1 and ' w ' not in A+c: continue
    for e2 in ('q->m_8[q->m_28]',):
     for p in itertools.permutations(['r = %s.m_0;'%e1,'*z = q->m_12;','%s.m_8 = 0;'%e2]):
      V.append(h+'u32 f(Fq* q, u32* z, u32* ix) { *z = 0; fn_0105af08(&q->m_32, 0); u32 r = 0; %s { %s } fn_0105af28(&q->m_32); return r; }\n// as ._Z1fP2FqPjS1_ 00b33998\n'%(c,A+' '+' '.join(p)))
     V.append(h+'u32 f(Fq* q, u32* z, u32* ix) { *z = 0; fn_0105af08(&q->m_32, 0); u32 r = 0; %s { %s u32 v = %s.m_0; *z = q->m_12; %s.m_8 = 0; r = v; } fn_0105af28(&q->m_32); return r; }\n// as ._Z1fP2FqPjS1_ 00b33998\n'%(c,A,e1,e2))
     V.append(h+'u32 f(Fq* q, u32* z, u32* ix) { *z = 0; fn_0105af08(&q->m_32, 0); u32 r = 0; %s { %s u32 v = q->m_12; r = %s.m_0; *z = v; %s.m_8 = 0; } fn_0105af28(&q->m_32); return r; }\n// as ._Z1fP2FqPjS1_ 00b33998\n'%(c,A,e1,e2))
go('00b33998',V)
