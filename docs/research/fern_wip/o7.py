import fam; from fam import *
F.clear()
H='''extern "C" { u32 fn_01059248(u32, u16*, u32); void fn_00b2a538(void*); void fn_00bc8190(void*); }
#define TR __asm__ volatile ("tw 31,1,1")
struct E8 { u8 u; u32 g; };
struct Pm { int a, b; u32 q; int c[3]; u32 n; char x[580]; E8 e[4]; AT };
'''
AT={'a':'E8& at(u32 i) { if (i >= n) TR; return e[i]; }','b':'E8* at(u32 i) { if (i >= n) TR; return &e[i]; }','c':'E8& at(u32 i) { if (!(i < n)) { TR; } return e[i]; }'}
B={'0':'void f(Pm* t, u32 k) { if (k == 0xffffffff) return; if (t->at(k >> 16).g != (k & 0xffff)) return; E8& o = t->at(k >> 16); if (!o.u) return; u16 m = 1 << (k >> 16); if (fn_01059248(t->q, &m, 1)) TR; o.u = 0; }',
'1':'void f(Pm* t, u32 k) { if (k == 0xffffffff) return; u32 i = k >> 16; if (t->at(i).g == (k & 0xffff)) { E8& o = t->at(i); if (o.u) { u16 m = 1 << i; if (fn_01059248(t->q, &m, 1)) TR; o.u = 0; } } }',
'2':'void f(Pm* t, u32 k) { if (k == 0xffffffff) return; u32 g = k & 0xffff, i = k >> 16; if (g != t->at(i).g) return; E8& o = t->at(i); if (o.u == 0) return; u16 m = 1 << i; if (fn_01059248(t->q, &m, 1) != 0) TR; o.u = 0; }',
'3':'static inline bool ok(Pm* t, u32 k) { u32 i = k >> 16; return t->at(i).g == (k & 0xffff); }\nvoid f(Pm* t, u32 k) { if (k == 0xffffffff) return; if (!ok(t, k)) return; u32 i = k >> 16; E8& o = t->at(i); if (o.u) { u16 m = 1 << i; if (fn_01059248(t->q, &m, 1)) TR; o.u = 0; } }'}
for a in AT:
  for b in B:
    bb=B[b] if a!='b' else B[b].replace('t->at(k >> 16).','t->at(k >> 16)->').replace('t->at(i).','t->at(i)->').replace('E8& o','E8* o').replace('o.u','o->u')
    F.setdefault('00b2ac1c',[]).append((a+b,W+H.replace('AT',AT[a])+bb+'\n// as ._Z1fP2Pmj 00b2ac1c\n'))
s=open(os.environ['S']+'/hkok/00b27f08.cpp').read()
hd=s[s.index('extern "C" { void fn_00b2decc'):s.index('void f(Pl** h')]
hd=hd.replace('extern "C" void fn_00b2ac1c(void*, u32);','extern "C" { void fn_00b2ac1c(void*, u32); void fn_00b2a538(void*); void fn_00bc8190(void*); }')
SA={'0':'d = 0; cap = 0; n = 0;','1':'n = 0; d = 0; cap = 0;','2':'cap = 0; d = 0; n = 0;','3':'cap = 0; n = 0; d = 0;'}
XT=[('struct Pl {','struct Px { char x[768]; ~Px() { fn_00b2a538(this); } };\nstruct Pl { ~Pl() {} ','char x[768];','Px x;'),('struct Pl {','struct Pl { ~Pl() { fn_00b2a538(x); }','','')]
for q in SA:
  for j,(a,b,c,d) in enumerate(XT):
    t=hd.replace('d = 0; cap = 0; n = 0;',SA[q],1).replace(a,b,1).replace(c,d) if c else hd.replace('d = 0; cap = 0; n = 0;',SA[q],1).replace(a,b,1)
    if j==0: t=hd.replace('d = 0; cap = 0; n = 0;',SA[q],1).replace('char x[768];','Px x;').replace(a,b,1)
    for m,bd in enumerate(('void f(Pl** h) { delete *h; }','void f(Pl** h) { Pl* p = *h; if (p) { p->~Pl(); fn_00bc8190(p); } }','struct Hh { Pl* p; Hh(); ~Hh(); };\nHh::~Hh() { if (p) { p->~Pl(); fn_00bc8190(p); } }')):
      F.setdefault('00b2811c',[]).append((q+str(j)+str(m),W+t+bd+'\nvoid stub_end() {}\n// as %s 00b2811c\n'%('._ZN2HhD1Ev' if m==2 else '._Z1fPP2Pl')))
if __name__=='__main__': main()
