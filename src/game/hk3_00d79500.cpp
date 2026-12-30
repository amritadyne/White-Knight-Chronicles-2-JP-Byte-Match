#include "wkc2.h"
extern "C" { void fn_00dd30dc(); void fn_00dd30d4(); void fn_00dd30d0(); void fn_00dd30d8(); void fn_00d77a58(); void fn_00d77a68(); void fn_00d77a6c(); }
typedef void (*F)(); enum EN { EN0, EN31 = 31, ENn = -1 };
struct RO { virtual ~RO(); virtual void v2(); u16 ms, rc; RO() : rc(1) {} void ar() const __asm__("fn_00c91ca4"); };
struct A2 { F a, b, c, d; bool sp, ip; A2() : sp(false), ip(false) {} };
struct A3 { F a, b, c, d, e, f, g, h, i, j, k; F l; u8 x, y, z; int t; A3() { x = false; y = false; z = false; g = 0; h = 0; i = 0; j = 0; k = 0; } };
struct A3p : A3 { u32 p[2]; };
struct Db { u8 a, b, p; };
struct Ar { void* d; int n; int c; Ar() : d(0), n(0), c(0x80000000) {} ~Ar(); };
struct TT { u8 e[32][32]; }; struct Tx { u8 a[32][32], b[32][32]; A2 x[64]; u32 y[4]; u8 c[32][32], d[32][32]; void z(int i, int j) { d[i][j] = 0; a[i][j] = 0; c[i][j] = 0; b[i][j] = 0; } }; struct Ty { u8 a; u8 z0[1023]; u8 b; u8 z1[2319]; u8 c; u8 z2[1023]; u8 d; };
struct Rw { Db e[32]; }; struct T32 { Db e[32][32]; Db& g(int i, int j) { return e[i][j]; } void s(int i, int j, int v) { e[i][j].p = v; } }; static inline void sg(Db* d, int i, int j, int v) { d[i * 32 + j].p = v; }
struct D : RO { F df; RO* fa[8][8]; u32 y0; u32 mk[32]; int n3; u32 y1[3]; u8 t0[32][32], t1[32][32]; A2 a2[64]; int n2; u32 y2[3]; u8 t2[32][32], t3[32][32]; A3p a3[16]; u8 z[752]; bool en, b5, b6, dg; Ar ar_; Db* d0; Db* d1; Db* d2; Db* d3;
  void cz() { t3[0][0] = 0; t0[0][0] = 0; t2[0][0] = 0; t1[0][0] = 0; } inline void cl(int i, int j) { u8* p = &t0[i][j]; p[4368] = 0; p[0] = 0; p[3344] = 0; p[1024] = 0; } inline void st(int i, int j, int v) { t3[i][j] = v; t0[i][j] = v; t2[i][j] = v; t1[i][j] = v; }
  D(F f, RO* c); virtual ~D(); void rn() __asm__("fn_00d7cc68"); };
D::D(F f, RO* c) : df(f) { d0 = 0; d1 = 0; d2 = 0; d3 = 0; en = false; dg = true; n2 = 0; b6 = false;
  for (int i = 0; i < 8; i++) for (int j = 0; j < 8; j++) { fa[i][j] = c; if (c) c->ar(); }
  for (int i = 0; i < 32; i++) mk[i] = 1 << i;
  n3 = 1; n2 = 1;
  for (int i = 0; i < 32; i++) for (int j = 0; j < 32; j++) { if (d0) { ((T32*)d0)->e[i][j].p = 100; ((T32*)d1)->e[i][j].p = 100; ((T32*)d2)->e[i][j].p = 100; ((T32*)d3)->e[i][j].p = 100; } t0[i][j] = 0; t2[i][j] = 0; t1[i][j] = 0; t3[i][j] = 0; }
  { A2& x = a2[0]; x.a = fn_00dd30dc; x.b = fn_00dd30d4; x.c = fn_00dd30d0; x.d = fn_00dd30d8; x.sp = false; x.ip = true; }
  { A3& x = a3[0]; x.a = fn_00d77a58; x.b = fn_00d77a68; x.l = fn_00d77a6c; x.c = 0; x.d = 0; x.e = 0; x.f = 0; x.g = 0; x.h = 0; x.k = 0; x.i = 0; x.j = 0; x.t = 0; }
  rn(); en = false;
  if (d2) { for (int i = 0; i < 32; i++) for (int j = 0; j < 32; j++) { ((T32*)d2)->e[i][j].p = 100; ((T32*)d3)->e[i][j].p = 100; } }
  b5 = false; }
// as ._ZN1DC2EPFvvEP2RO 00d79500
// as ._ZN1DC1EPFvvEP2RO 00d79b20
