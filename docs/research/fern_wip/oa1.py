import nz1; from nz1 import *
F.clear()
for bv in ('struct B { virtual void v0(); };\n','struct B { virtual ~B(); };\n',''):
  for ob in ('u32 o[8]; u16 g[8];','void* o[8]; u16 g[8];'):
    for w in ('for (u32 i = 0; i < 8; i++) { g[i] = 0; o[i] = 0; }','for (int i = 0; i < 8; i++) { g[i] = 0; o[i] = 0; }','for (int i = 0; i < 8; i++) { o[i] = 0; g[i] = 0; }','for (u32 i = 0; i < 8; ++i) { o[i] = 0; g[i] = 0; }'):
      if bv=='': K('00ae542c','T',z+'struct T { virtual void v0(); %s T(); };\nT::T() { %s }'%(ob,w))
for w in range(4):
  for vd in ('virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual void v4();',):
   for g in ('extern G g __asm__("lbl_GG");','G g __asm__("lbl_GG");'):
    b=['if (g.p == 0) { O* n = fn_00ae81e4(); if (n != g.p) { if (g.p) g.p->v4(); g.p = n; } } return g.p;','if (g.p == 0) g.set(fn_00ae81e4()); return g.p;','if (!g.p) { O* n = fn_00ae81e4(); O* o = g.p; if (n != o) { if (o) o->v4(); g.p = n; } } return g.p;','if (g.p != 0) return g.p; g.set(fn_00ae81e4()); return g.p;'][w]
    C('00ae582c','v',z+'struct O { %s };\nextern "C" O* fn_00ae81e4();\nstruct G { u32 a, b; O* p; void set(O* n) { if (n != p) { if (p) p->v4(); p = n; } } };\n%s\nO* f() { %s }'%(vd,g,b))
if __name__=='__main__':
    for a in (sys.argv[1:] or list(F)): r=par(a,F[a],25); print([(x[0],x[2][-7:-4]) for x in r][:4])
