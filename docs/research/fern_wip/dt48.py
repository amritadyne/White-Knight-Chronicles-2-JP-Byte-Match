from dt43 import *
if __name__=='__main__':
  from dtt import best
  RAa='extern "C" { void fn_00bc37f0(void*); void* fn_000f3574(void*, u32, u32); }\nstruct RA { void* p; void rel() { if (p) { fn_00bc3750(p); p = 0; } } RA() __asm__("fn_00bc3830"); RA(const RA& o) { p = o.p; if (p) fn_00bc37f0(p); } ~RA() { rel(); } RA& operator=(const RA& o) { if (this != &o) { rel(); p = o.p; if (p) fn_00bc37f0(p); } return *this; } };\n'
  ris=['struct RI { int k; RA a; RI() : k(0) {} RI(int q, const RA& b) : k(q), a(b) {} ~RI() {} };\n','struct RI { int k; RA a; RI() : k(0) {} RI(int q, const RA& b) : k(q), a(b) {} ~RI() {} RI& operator=(const RI& o) { k = o.k; a = o.a; return *this; } };\n','struct RI { int k; RA a; RI() : k(0) {} RI(int q, const RA& b) : k(q), a(b) {} RI& operator=(const RI& o) { k = o.k; a = o.a; return *this; } };\n']
  rbs=['struct RB { volatile int n; RI e[1]; RB(RI i) : n(0) { n = 0; e[0] = i; }','struct RB { int n; RI e[1]; void st(const RI& i) { *(volatile int*)&n = 0; e[0] = i; } RB(const RI& i) : n(0) { st(i); }','struct RB { int n; RI e[1]; RB(const RI* i) : n(0) { *(volatile int*)&n = 0; for (int q = 0; q < 1; q++) e[q] = i[q]; }','struct RB { volatile int n; RI e[1]; RB(const RI& i) : n(0) { n = 0; e[0] = i; }','struct Cn { volatile int n; Cn() { n = 0; } };\nstruct RB { Cn c; RI e[1]; RB(const RI& i) { c.n = 0; e[0] = i; }','struct RBa { int n; RBa() : n(0) {} ~RBa() {} };\nstruct RB : RBa { RI e[1]; RB(const RI& i) { n = 0; e[0] = i; }','struct RB { int n; RI e[1]; RB(const RI& i) : n(0) { ref_put(&n); e[0] = i; }']
  fs=['RI i(k, a); return new RB(&i);','RI i[1] = { RI(k, a) }; return new RB(i);','return new RB(RI(k, a));','RI i(k, a); return new RB(i);']
  for r in ris:
   for b in rbs:
    for f in fs:
     best.pop('00bdf03c',None); print('#',ris.index(r),rbs.index(b),fs.index(f)); D('00bdf03c',R+RAa+'static inline void ref_put(volatile int* n) { *n = 0; }\n'+r+b+' void* operator new(__SIZE_TYPE__ n) { return fn_000f3574(0, n, 16); } void operator delete(void* p) { fn_000f3500(0, p, 12); } };\nextern "C" RB* fn_00bdf03c(const RA& a, int k) { '+f+' }\n','.fn_00bdf03c')
