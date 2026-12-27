from nb import *
import itertools
exec(re.search(r"(?m)^Z=.*\ndef z.*",open(S+'/n1.py').read())[0])
E=[]
def c(mem,body,pre=''): return [(Z,pre+'struct Cv$ : B0$ { %s Cv$(); virtual ~Cv$(); };\nCv$::Cv$() %s'%(mem,body))]
for m,q in [('int a; int b[3]; int c;',['for (int i = 0; i < 3; i++) b[i] = 0;','b[0] = 0; b[1] = 0; b[2] = 0;','for (u32 i = 0; i < 3; i++) b[i] = 0;'])]:
  for x in q:
    for o in ['c = 0; X a = 0;','X c = 0; a = 0;','a = 0; X c = 0;','c = 0; a = 0; X','a = 0; c = 0; X']: E.append(c(m,'{ '+o.replace('X',x)+' }'))
    E.append(c(m,': a(0), c(0) { %s }'%x)); E.append(c(m,': a(0) { c = 0; %s }'%x))
for cc in ['V3$() { x = 0; y = 0; z = 0; }','V3$() : x(0), y(0), z(0) {}','V3$(int a, int b, int c) : x(a), y(b), z(c) {}']:
  pre='struct V3$ { u32 x, y, z; %s };\n'%cc
  dv='b(0, 0, 0)' if 'int a' in cc else 'b()'
  for t in ['{ c = 0; a = 0; }','{ a = 0; c = 0; }',': a(0), DV, c(0) {}',': a(0), DV { c = 0; }']:
    if 'int a' in cc and 'DV' not in t: t=': '+dv+' '+t
    E.append(c('int a; V3$ b; int c;',t.replace('DV',dv),pre))
N('00b23cfc','00b23bcc',E,show=1500)
N('00b2b1b0','00b2aec8',[[('_Z10f$P11Pl$j','_Z10f$P11Hd$j'),('struct Pl$',h+'\nstruct Pl$'),('Pl$* p, u32 h) { T$* t = &p->at(p->fi(h));',x)] for h,x in [('struct Pl$; struct Rf$ { Pl$* p; Pl$* operator->() const { return p; } }; struct Hd$ { Rf$ q; };','Hd$* z, u32 h) { T$* t = &z->q->at(z->q->fi(h));'),('struct Pl$; struct Rf$ { Pl$* p; Pl$& operator*() const { return *p; } }; struct Hd$ { Rf$ q; };','Hd$* z, u32 h) { Pl$& p = *z->q; T$* t = &p.at(p.fi(h));'),('struct Pl$; struct Rf$ { Pl$* p; operator Pl$*() const { return p; } }; struct Hd$ { Rf$ q; };','Hd$* z, u32 h) { Pl$* p = z->q; T$* t = &p->at(p->fi(h));')]],show=600)
