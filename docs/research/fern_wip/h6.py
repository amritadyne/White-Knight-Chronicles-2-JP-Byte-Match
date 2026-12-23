from hdr import *
P0='struct K { vm_mat4 m; u32 f; float a, b; u8 c; %s };\nextern "C" K* stubx_00980b90(int);\nextern "C" { static __attribute__((noinline)) K* stub_00980b90(int a) { __asm__(""); return (K*)a; } }\n'
C0=['','inline K() {}\n inline K& operator=(const K& o) { m = o.m; f = o.f; a = o.a; b = o.b; c = o.c; return *this; }','inline K() {}\n inline K& operator=(const K& o) { m = vm_copy(o.m); f = o.f; a = o.a; b = o.b; c = o.c; return *this; }']
B=[]
for init in ('K t = k;','K t(k);','K t; t = k;','K t; t.m = k.m; t.f = k.f; t.a = k.a; t.b = k.b; t.c = k.c;'):
  for q in ('*p = t; p->f |= 1;','t.f |= 1; *p = t;'):
    B.append('void fn_00984310(int a, const K& k) { K* p = stub_00980b90(a); if (p) { %s %s } }'%(init,q))
    B.append('static inline void set(K* p, K t) { %s }\nvoid fn_00984310(int a, const K& k) { K* p = stub_00980b90(a); if (p) { set(p, k); } }'%q)
B+=['static inline K g(const K& k) { K t = k; t.f |= 1; return t; }\nvoid fn_00984310(int a, const K& k) { K* p = stub_00980b90(a); if (p) { *p = g(k); } }',
'static inline K g(const K& k) { K t = k; return K(t); }\nvoid fn_00984310(int a, const K& k) { K* p = stub_00980b90(a); if (p) { *p = g(k); p->f |= 1; } }',
'inline void* operator new(unsigned long, void* p) { return p; }\nvoid fn_00984310(int a, const K& k) { K* p = stub_00980b90(a); if (p) { new (p) K(k); p->f |= 1; } }']
C0.append('inline K() {}\n inline K(const K& o) : m(o.m), f(o.f), a(o.a), b(o.b), c(o.c) {}')
for i,c in enumerate(C0):
    for j,b in enumerate(B): print(i,j,end=' '); run({'':[]},{0x984310:P0%c+b})
