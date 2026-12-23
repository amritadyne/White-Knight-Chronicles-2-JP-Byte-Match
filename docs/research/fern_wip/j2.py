from fam import *; import fam, itertools
from i4 import MK
F.clear()
NW='void* operator new(unsigned int n) { return fn_00b2e000(n); } void operator delete(void* p, unsigned int n) { fn_00b2dfdc(p, n); }'
ad('00af8578','._Z1fP1TPvS1_P2Rx','extern "C" { void fn_00c61ff4(void*, const Op&); void fn_00b497b8(void*, void*, void*, void*); }\nstruct E { char c[48]; };\nstruct H { char c[72]; E e[1]; };\nstruct T { int z[47]; int q[9]; H* h; int n; };\nvoid f(T* t, void* a, void* b, Rx* p) { fn_00c61ff4(t->q, Op(p)); fn_00b497b8(a, b, p, &t->h->e[t->n++]); }','extern "C" { void fn_00c61ff4(void*, const Op&); void fn_00b497b8(void*, void*, void*, void*); }\nstruct E { char c[48]; };\nstruct H { char c[72]; E e[1]; };\nstruct T { int z[47]; int q[9]; H* h; int n; };\nvoid f(T* t, void* a, void* b, Rx* p) { fn_00c61ff4(t->q, Op(p)); int k = t->n; t->n = k + 1; fn_00b497b8(a, b, p, &t->h->e[k]); }')
SET='void set(char* q, u32 m) { if (p && n) fn_00b2e380(p, n); n = m; p = q; } void asg(const char* s) { %s } '
AS=['if (s) { u32 m = fn_00bc8710(s) + 1; char* q = (char*)fn_00b2e4dc(m, 8); if (q) { fn_00bc87a0(q, s); set(q, m); } } else { char* q = (char*)fn_00b2e4dc(1, 8); if (q) { *q = 0; set(q, 1); } }',
'if (s) { u32 m = fn_00bc8710(s) + 1; char* q = (char*)fn_00b2e4dc(m, 8); if (!q) return; fn_00bc87a0(q, s); set(q, m); } else { char* q = (char*)fn_00b2e4dc(1, 8); if (!q) return; *q = 0; set(q, 1); }',
'if (!s) { char* q = (char*)fn_00b2e4dc(1, 8); if (!q) return; *q = 0; set(q, 1); } else { u32 m = fn_00bc8710(s) + 1; char* q = (char*)fn_00b2e4dc(m, 8); if (!q) return; fn_00bc87a0(q, s); set(q, m); }']
for a in AS:
    ad('00af7260','._Z1fP1TPKc','struct T { int z[5]; Bf b; };\nvoid f(T* t, const char* s) { t->b.asg(s); }',p=PF.replace('struct Bf { u32 n; char* p; Bf()','struct Bf { u32 n; char* p; '+SET%a+'Bf()'))
A1='if (s) { u32 m = fn_00bc8710(s) + 1; char* q = (char*)fn_00b2e4dc(m, 8); if (q) { fn_00bc87a0(q, s); set(q, m); } }'
for a in (A1,A1.replace('if (q) { fn_00bc87a0(q, s); set(q, m); }','if (!q) return; fn_00bc87a0(q, s); set(q, m);')):
  for h in ('struct L1 : stub_C { int z; virtual ~L1() {} };\nstruct LB : L1, Bf { virtual ~LB() {} };\nstruct T : LB {','struct L1 : stub_C { int z; Bf b; virtual ~L1() {} };\nstruct T : L1 {','struct L1 : stub_C { int z; virtual ~L1() {} };\nstruct T : L1 { Bf b;'):
    for k,m in enumerate(('Ar<Op> a, b, c;','Ar<Op> a[3];')):
      c='b.asg' if 'Bf b' in h else 'asg'
      if 'L1 : stub_C { int z; Bf b' in h: m=m.replace('a, b, c','a, q, c')
      elif 'Bf b;' in h: m=m.replace('a, b, c','a, q, c')
      for bb in ('T(const char* s) { %s(s); } virtual ~T(); };\nT* f(void*, const char* s) { return new T(s); }'%c,'T() {} virtual ~T(); };\nT* f(void*, const char* s) { T* t = new T; t->%s(s); return t; }'%c):
        ad('00b1bdb4','._Z1fPvPKc',h+' '+m+' '+bb,p=PF.replace('struct Bf { u32 n; char* p; Bf()','struct Bf { u32 n; char* p; '+SET%a+'Bf()'))
G='extern "C" { extern void* gv; extern const char sA[], sB[], sC[]; extern u32 tb[]; int fn_00bc97a0(const char*, const char*) throw(); enum K2 { k2a, k2b, k2c, k2d }; enum K3 { k3a, k3b, k3c, k3d, k3e, k3h = 7 }; void fn_00b7e84c(void*, void**, void*, void*, K2, u8); void fn_00b76c14(void*, void*, void*); void fn_00b7abd4(void*, void**, void*); void fn_00b84d80(void*, u32); void fn_00b84d78(void*, u32); void fn_00b87b1c(void*, void**, K3, void*, u8); }\n'
L='struct L1 : stub_C { int z; virtual ~L1() {} };\n'; LB='struct LB : L1, Bf { virtual ~LB() {} };\n'
for k,e in enumerate(('k == 1 ? k2b : k == 2 ? k2a : k2c','(K2)(k == 1 ? 1 : k != 2 ? 2 : 0)','(K2)(k == 1 ? 1 : (k != 2) * 2)')):
  for b in ('T* t = new T; fn_00b7e84c(gv, &t->a, y, y, %s, s ? s[3] : 0);','T* t = new T; u8 m = s ? s[3] : 0; fn_00b7e84c(gv, &t->a, y, y, %s, m);'):
    ad('00b5a74c','._Z1fPvS_S_iPKh',G+L+'struct T : L1 { void* a; T() : a(0) {} virtual ~T(); };\nT* f(void*, void* x, void* y, int k, const u8* s) { '+b%e+' fn_00b76c14(t->a, x, y); return t; }')
TB=G+L+LB+'struct T : LB { void* a; T() : a(0) {} virtual ~T(); };\n'
ad('00b5ac68','._Z1fPvP2Rxi',*['struct Rx { int z[4]; void* q; };\n'+TB+x+'T* f(void*, Rx* o, int k) { T* t = new T; fn_00b7abd4(gv, &t->a, o->q); fn_00b84d80(t->a, tb[k]); '+b+' return t; }' for x,b in (('','u32 v = 43748; if (k == 25) v = 43667; fn_00b84d78(t->a, v & 43767);'),('','u32 v = 43748; if (k == 25) { v = 43667; fn_00b84d78(t->a, v & 43767); } else fn_00b84d78(t->a, v & 43767);'),('static inline void st(T* t, u32 v) { fn_00b84d78(t->a, v & 43767); }\n','if (k == 25) st(t, 43667); else st(t, 43748);'))])
KF='static inline K3 kf(const char* s) { if (s) { if (!fn_00bc97a0(s, sA)) return k3a; if (!fn_00bc97a0(s, sB)) return k3b; if (!fn_00bc97a0(s, sC)) return k3c; } return k3e; }\n'
KG='static inline K3 kf(const char* s) { K3 r = k3e; if (s) { if (fn_00bc97a0(s, sA) == 0) r = k3a; else if (fn_00bc97a0(s, sB) == 0) r = k3b; else if (fn_00bc97a0(s, sC) == 0) r = k3c; } return r; }\n'
ad('00b5a87c','._Z1fPvS_S_PKcPKh',*[TB+q+'T* f(void*, void* x, void*, const char* s, const u8* c) { '+b+' return t; }' for q in (KF,KG) for b in ('K3 k = kf(s); T* t = new T; fn_00b87b1c(gv, &t->a, k, x, c ? c[3] : 0);','K3 k = kf(s); T* t = new T; u8 m = c ? c[3] : 0; fn_00b87b1c(gv, &t->a, k, x, m);')])
DD='extern "C" { void %s(void*, const Op&); void %s(void*, const Op&, void*); }\nstruct C { int z[3]; %s C(const Op& o) { %s(this, o); } };\nstruct D { int z[%d]; %s D(const Op& o, void* x) { %s(this, o, x); } };\n'
ad('00b25e54','._Z1fPvP2RxS_',*[DD%('fn_00b254a4','fn_00b263d8',NW,'fn_00b254a4',5,NW,'fn_00b263d8')+'D* f(void*, Rx* p, void* x) { '+b+' }' for b in ('Op a(p); Op c((Rx*)new C(a)); return new D(c, x);','Op a(p); return new D(Op((Rx*)new C(a)), x);','Op a(p); Op c((Rx*)new C(a)); D* d = new D(c, x); return d;')])
D8='extern "C" { Rx* fn_00af73a0(void*, const Op&); void fn_00afe49c(void*, const Op&, void*); }\nstruct D { int z[7]; %s D(const Op& o, void* x) { fn_00afe49c(this, o, x); } };\n'%NW
ad('00af7824','._Z1fPvRK2OpS_',*[D8+'D* f(void* t, const Op& o, void* x) { '+b+' }' for b in ('Op r(fn_00af73a0(t, Op(o))); return new D(Op(r), x);','Op r = fn_00af73a0(t, Op(o)); D* d = new D(Op(r), x); return d;')])
if __name__=='__main__': main()
