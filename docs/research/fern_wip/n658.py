import os,sys; S=os.environ['S']; sys.path.insert(0,S); import n654; from n654 import *
W='struct Wz { E v; }; union Uz { E e; short h; };\n'
AT={'w':'static inline '+AI+'E at(const E* p) { Wz c = *(const Wz*)p; return c.v; }','x':'static inline '+AI+'E at(const E* p) { Uz c; c.h = *(const short*)p; return c.e; }','y':'static inline '+AI+'E at(const E* p) { Uz c = *(const Uz*)p; return c.e; }','z':'static inline '+AI+'const E& at(const E* p) { return *p; }','v':'static inline '+AI+'E at(const E* p) { E c = *p; const E* q = &c; return *q; }','u':'static inline E at(const E* p) { Wz c; c.v = *p; return c.v; }'}
C1=['Z <= at(p + n)','at(p + n) >= Z']; C2=['p[n] <= Q','at(p + n) <= Q']
IF={'0':'const E* p = v.my(); if (*p == M) neg = true, ++p;'}
J=[]
import itertools
LP.clear()
for i,j in itertools.product((0,1),(0,1)): LP['%d'%(i*2+j)]="for (n = 0; %s && %s; ++n) ;"%(C1[i],C2[j])
for ks,d in (('znaecpih',DTX),('znae','  ~Bs() { tidy(true); }')):
 for zz in ('E','const E&','const E'):
  for t,n,sy in gen(ai(HB.replace(TD,d),ks),zz):
   if n[-1]=='1' or n[3]!='0' or n[2]!='0': continue
   for an,at in AT.items():
    for m in '05':
      J.append((aisr.app(t.replace(MK0,W+at+'\n'+MKX[m]),(),'',584),'_'.join((ks,zz,n,an,m))))
if __name__=='__main__':
  print(len(J)); r=shape(a,sy,J,['-O2']); print([x[:2] for x in r][:9]); rr=run(a,sy,[J[x[2]] for x in r[:80]],['-O2']); print(rr[:3])
  open(S+'/mp_0103fdec.cpp','w').write(J[r[rr[0][2]][2]][0])
