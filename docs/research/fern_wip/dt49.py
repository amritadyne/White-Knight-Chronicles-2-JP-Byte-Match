from dt43 import *
if __name__=='__main__':
  from dtt import best
  T='extern "C" { void fn_00bc37f0(void*); void* fn_000f3574(void*, u32, u32); }\nstruct RA { void* p; void rel() { if (p) { fn_00bc3750(p); p = 0; } } RA() __asm__("fn_00bc3830"); RA(const RA& o) { p = o.p; if (p) fn_00bc37f0(p); } ~RA() { @1@ } RA& operator=(const RA& o) { if (this != &o) { rel(); p = o.p; if (p) fn_00bc37f0(p); } return *this; } };\nstruct RI { int k; RA a; RI() : k(0) {} RI(int q, const RA& b) : k(q), a(b) {} @2@ };\nstruct RB { volatile int n; RI e[1]; @3@ void* operator new(__SIZE_TYPE__ n) { return fn_000f3574(0, n, 16); } void operator delete(void* p) { fn_000f3500(0, p, 12); } };\nextern "C" RB* fn_00bdf03c(const RA& a, int k) { @4@ }\n'
  n=0
  for a in ('rel();','if (p) fn_00bc3750(p); p = 0;','if (p) { fn_00bc3750(p); p = 0; }'):
   for b in ('','~RI() {}','RI& operator=(const RI& o) { k = o.k; a = o.a; return *this; }'):
    for c in ('RB(const RI& i) : n(0) { n = 0; e[0] = i; }','RB(const RI* i) : n(0) { n = 0; for (int q = 0; q < 1; q++) e[q] = i[q]; }','RB(int k, const RA& a) : n(0) { n = 0; e[0] = RI(k, a); }','RB(const RI i[1]) : n(0) { n = 0; e[0] = i[0]; }','RB(RI i) : n(0) { n = 0; e[0].k = i.k; e[0].a = i.a; }'):
     for d in (('RI i(k, a); return new RB(&i);','RI i[1] = { RI(k, a) }; return new RB(i);') if '* i' in c or '[1])' in c else ('return new RB(k, a);',) if 'int k' in c else ('return new RB(RI(k, a));','RI i(k, a); return new RB(i);','struct L { RI i; L(int k, const RA& a) : i(k, a) {} } l(k, a); return new RB(l.i);')):
      best.pop('00bdf03c',None); n+=1; print('#',n,a[:20],'|',b[:8],'|',c[:14],'|',d[:16],end=' '); D('00bdf03c',R+T.replace('@1@',a).replace('@2@',b).replace('@3@',c).replace('@4@',d),'.fn_00bdf03c')
