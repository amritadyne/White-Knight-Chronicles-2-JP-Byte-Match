from dt34 import *
if __name__=='__main__':
  X=X0%12
  pre=R+X+'struct N { char p[16]; u64 f : 18, g : 1, h : 45; };\nextern void* g_p;\n'+loc('u8','0023a83c','void*, void*, N**, N**, X*')+loc('u8','002468d8','void*, N*, N*, X*, u8, u8')
  for d in ('N* m = 0; N* n = 0;','N* n = 0; N* m = 0;','N* n; N* m; m = 0; n = 0;','N* m; N* n; m = 0; n = 0;'):
    b='r = stub_0023a83c(p, a, &m, &n, &x) ? stub_002468d8(p, m, n, &x, b, @) : 0;'
    D('0024722c',pre+'extern "C" int fn_0024722c(void* a, u8 b) { int r = 0; void* p = g_p; if (p) { '+d+' X x; '+b.replace('@','n->g')+' } return r; }\n','.fn_0024722c')
    D('00247120',pre+'extern "C" int fn_00247120(void* a, u8 b, u8 c) { int r = 0; void* p = g_p; if (p) { '+d+' X x; '+b.replace('@','c')+' } return r; }\n','.fn_00247120')
  Y='extern "C" X fn_00563dcc(void*, u16);\nextern "C" void* fn_0054bb50();\nextern "C" void fn_00c2e09c(void*);\nextern "C" void fn_00557d00(X*, void*);\nstruct Y { char p[40]; u16 h; Y() { fn_00c2e09c(this); } };\nstatic inline u16 yy(X& x) { Y y; fn_00557d00(&x, &y); return y.h; }\n'
  for b in ('r = fn_0055b318(&x) ? yy(x) : 0;','if (fn_0055b318(&x)) r = yy(x);'):
   D('0054ae24',R+X+B3+Y+'extern "C" int fn_0054ae24(u16 k) { int r = 0; void* p = fn_0054bb50(); if (p) { X x = fn_00563dcc(p, k); '+b+' } return r; }\n','.fn_0054ae24')
  for w in ('a = 3; b = k; c = t; d = i;','b = k; a = 3; d = i; c = t;','d = i; b = k; a = 3; c = t;','c = t; b = k; a = 3; d = i;'):
   D('0056b8cc',R+X0%12+'extern "C" u16 fn_00559934(void*);\n'+loc('int','005648d0','void*')+loc('int','0056b89c','void*, X*, u32')+loc('int','0055ea14','void*, void*')+'struct T { int a; u8 b; };\nstruct Ms { u32 a; u8 b; void* c; u16 d; Ms(void* t, u8 k, u16 i) { '+w+' } };\nextern "C" void fn_0056b8cc(T* t) { int n = stub_005648d0(t); for (int i = 0; i != n; i++) { X x; stub_0056b89c(t, &x, i); Ms m(t, t->b, fn_00559934(&x)); stub_0055ea14(t, &m); } }\n','.fn_0056b8cc')
  for f in ('int f_(void* a, void* b, void* c, void* d) { if (!a || !c) return 0; O o; fn_00072618(&o); int r = fn_00072698(&o, c, d); fn_00bc31f0(a, &o); return r; }','int f_(void* a, void* b, void* c, void* d) { if (a) { if (c) { O o; fn_00072618(&o); int r = fn_00072698(&o, c, d); fn_00bc31f0(a, &o); return r; } } return 0; }','int f_(void* a, void* b, void* c, void* d) { if (!a || !c) return 0; O o; fn_00072618(&o); bool r = fn_00072698(&o, c, d); fn_00bc31f0(a, &o); return r; }','int f_(void* a, void* b, void* c, void* d) { u8 r = 0; if (a && c) { O o; fn_00072618(&o); r = fn_00072698(&o, c, d); fn_00bc31f0(a, &o); } return r; }','int f_(void* a, void* b, void* c, void* d) { bool r = false; if (a && c) { O o; fn_00072618(&o); r = fn_00072698(&o, c, d); fn_00bc31f0(a, &o); } return r; }'):
   for ty in ('u8','bool','int'):
    D('0006d0bc',R+'struct O { O() __asm__("fn_00072690"); ~O() __asm__("fn_00072614"); char p[128]; };\nextern "C" { void fn_00072618(void*); '+ty+' fn_00072698(void*, void*, void*); void fn_00bc31f0(void*, void*); }\n'+f+'\n','._Z2f_PvS_S_S_')
  E3=R+S3
  for s3 in ('extern "C" void fn_0002b8ec(S3, void*, int);','static inline void fr(S3 s, void* t) { fn_0002b8ec(s, t, 0); }','static inline void fr(const S3& s, void* t) { fn_0002b8ec(s, t, 0); }','static inline void fr(S3& s, void* t) { S3 q = s; fn_0002b8ec(q, t, 0); }'):
   cl='fn_0002b8ec(s, t, 0)' if 'fr' not in s3 else 'fr(s, t)'
   h=E3+(s3+'\n' if 'fr' in s3 else '')
   D('00c245b4',h+F('00bc6db0','void','void*')+'struct O0 { int a, b, c; ~O0() { a = 0; b = 0; c = 0; } };\nstruct O : O0 { ~O() { fn_00bc6db0(this); } };\nvoid f_(void* t, S3 s, O* o) throw() { o->~O(); '+cl+'; }\n','._Z2f_Pv2S3P1O')
   D('00c2cee8',h+F('006a8444','void','void*')+F('0004b3a4','void','void*')+'struct B0 { char p[380]; int a, b; ~B0() { fn_0004b3a4(this); } };\nstruct O : B0 { ~O() { a = 0; b = 0; fn_006a8444(this); } };\nvoid f_(void* t, S3 s, O* o) throw() { o->~O(); '+cl+'; }\n','._Z2f_Pv2S3P1O')
   D('00be792c',h+F('01057b68','void','int')+'struct O { int h; ~O() { if (h > 0) fn_01057b68(h); h = 0; } };\nvoid f_(void* t, S3 s, O* o) throw() { o->~O(); '+cl+'; }\n','._Z2f_Pv2S3P1O')
