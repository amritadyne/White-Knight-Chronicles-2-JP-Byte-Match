from nb import *
import itertools
exec(re.search(r"(?m)^Z=.*\ndef z.*",open(S+'/n1.py').read())[0])
B=[('_Z10f$P11Pl$j','_Z10f$P11Hd$j'),('struct Pl$','struct Pl$; struct Hd$ { Pl$* q; };\nstruct Pl$')]
b='Pl$* p, u32 h) { T$* t = &p->at(p->fi(h));'
N('00b2b1b0','00b2aec8',[B+[(b,x)] for x in ['Hd$* z, u32 h) { T$* t = &z->q->at(z->q->fi(h));','Hd$* z, u32 h) { u32 k = z->q->fi(h); T$* t = &z->q->at(k);','Hd$* z, u32 h) { Pl$& p = *z->q; T$* t = &p.at(p.fi(h));','Hd$* z, u32 h) { Pl$* p = z->q; u32 k = p->fi(h); T$* t = &p->at(k);','Hd$* z, u32 h) { Pl$*& p = z->q; T$* t = &p->at(p->fi(h));','Hd$* const z, const u32 h) { Pl$* const p = z->q; T$* t = &p->at(p->fi(h));']]+
 [B[:1]+[('struct Pl$','struct Pl$; struct Hd$ { Pl$* q; T$* gt(u32 h); };\nstruct Pl$'),('void f$(','T$* Hd$::gt(u32 h) { return &q->at(q->fi(h)); }\nvoid f$('),(b,'Hd$* z, u32 h) { T$* t = z->gt(h);')]],show=1500)
E=[]
for A in ['Aq','Ap','Au','Ar']:
  for o in ['f24 = 0; f34 = 0;','f34 = 0; f24 = 0;']:
    E.append([(Z,'struct Cv$ : B0$ { int f24; %s$<int> a; int f34; Cv$(); virtual ~Cv$(); };\nCv$::Cv$() { %s }'%(A,o))])
  E.append([(Z,'struct Cv$ : B0$ { int f24; %s$<int> a; int f34; Cv$(); virtual ~Cv$(); };\nCv$::Cv$() : f24(0), f34(0) {}'%A)])
  E.append([(Z,'struct Cv$ : B0$ { int f24; %s$<int> a; int f34; Cv$(); virtual ~Cv$(); };\nCv$::Cv$() : f24(0) { f34 = 0; }'%A)])
N('00b23cfc','00b23bcc',E,show=1500)
N('00b5159c','00b55028',[[(x,y)] for x,y in itertools.chain([('Pn$(u32 m) : p(0), n(0) { rs(m); }',q) for q in ['Pn$(u32 m) : n(0), p(0) { rs(m); }','Pn$(u32 m) : p(0), n(0) { al(m); }','Pn$(u32 m) : p(0), n(0) { if (m) al(m); }','Pn$(u32 m) : p(0), n(0) { if (m) { T$* q = (T$*)fn_00b2e4dc(m * sizeof(T$), 16); n = m; p = q; } }','Pn$(u32 m) : n(0), p(0) { if (m) { T$* q = (T$*)fn_00b2e4dc(m * sizeof(T$), 16); n = m; p = q; } }','Pn$(u32 m) { p = 0; n = 0; if (m) { T$* q = (T$*)fn_00b2e4dc(m * sizeof(T$), 16); n = m; p = q; } }','Pn$(u32 m) : p(0), n(0) { if (m) { n = m; p = (T$*)fn_00b2e4dc(m * sizeof(T$), 16); } }','Pn$(u32 m) : p(0), n(0) { if (m == n) return; p = 0; if (m) p = (T$*)fn_00b2e4dc(m * sizeof(T$), 16); n = m; }']],[('Pn$(u32 m) : p(0), n(0) { rs(m); }','Pn$(u32 m) : p(0), n(0) { rs(m); } ')])],show=1500)
