#include "wkc2.h"
#include "wkc2.h"
extern "C" void stub_any();
static inline int sc1(u64 a0, int k) { register u64 p0 __asm__("3") = a0; register u64 n __asm__("11") = k; __asm__ volatile ("sc" : "+r"(p0), "+r"(n) : : "r0", "r4", "r5", "r6", "r7", "r8", "r9", "r10", "r12", "lr", "ctr", "xer", "cr0", "cr1", "cr5", "cr6", "cr7", "memory"); return p0; }
extern "C" { void* fn_00c61740(void*, const char*); void* fn_00c6d290(void*, int); void* fn_00c6b7a8(void*); void* memset(void*, int, unsigned long); }
extern char co[] __asm__("lbl_01552ac0");
#define ASS(e, fl, ln) fn_00c61740(fn_00c6d290(fn_00c61740(fn_00c61740(fn_00c61740(fn_00c61740(fn_00c61740(fn_00c61740(fn_00c61740(co, "************Debug assertion Failure************\n"), "Equation [ "), e " ]\n"), "File [ "), fl), " ]\n"), "Line [ "), ln), " ]\n")
struct Md { u8 res, scan, conv, asp; u8 z[2]; u16 rr; };
struct Di { u8 port, cs; u16 lat; u8 n, st, rng, z[5]; u16 col[8]; float gam; Md m[32]; u8 ksv[32][5]; u8 z4[4]; u32 cnt; };
struct Rs { u16 w, h; };
struct Cf { u8 res, fmt, asp; u8 z[9]; u32 pitch; };
struct St { u8 state, cs; u8 z[6]; Md dm; };
struct C { volatile int w0; u32 w4, w8; char z[16]; bool b28; u16 w, h; };
extern "C" { int fn_0105adc8(u32, u32, Di*); int fn_0105ae08(u32, Rs*); int fn_0105ada8(u32, Cf*, void*, u32); int fn_0105ade8(u32, u32, St*); }
static inline bool ck(int e) { return e < 0; }
static inline int sz(int k) { if (k == 4) return 3; if (k == 5) return 2; if (k == 2) return 1; return 0; }
static inline int sx(C* c) { if (!c->b28) return 0; if (c->w0 == 4) return 3; if (c->w0 == 5) return 2; if (c->w0 == 2) return 1; return 0; }
static inline int sy(int k, bool b) { if (!b) return 0; switch (k) { case 4: return 3; case 5: return 2; case 2: return 1; } return 0; }
static inline u32 fr(Di& d, const u8* t, int s) { u32 n = d.n; for (int i = s; i <= 3; i++) { for (int j = 0; j != n; j++) if (t[i] == d.m[j].res) return t[i]; } return 1; }
static inline u8 fa(Di& d) { u32 n = d.n; for (int j = 0; j < n; j++) if (d.m[j].asp == 2) return 2; for (int j = 0; j != n; j++) if (d.m[j].asp == 1) return 1; return 0; }
int f(C* c) { Di d; fn_0105adc8(0, 0, &d); u8 t[4]; t[0] = 1; t[1] = 2; t[2] = 5; t[3] = 4; int s = c->b28 ? (c->w0 == 4 ? 3 : c->w0 == 5 ? 2 : c->w0 == 2 ? 1 : 0) : 0; u32 r = fr(d, t, s); u8 a = fa(d); Rs rs; fn_0105ae08(r, &rs); Cf cf = {}; cf.asp = a; cf.pitch = rs.w * 4; cf.res = r; cf.fmt = 0; if (__builtin_expect(fn_0105ada8(0, &cf, 0, 1) < 0, 0)) { fn_00c61740(fn_00c61740(fn_00c61740(ASS("0", "d:/project/PS3/lv5lib/level5_lib310/engine/build_mxlib/mxlib/source/mx_renderengine.cpp", 166), "-->"), "[mx] (error) cellVideoOutConfigure() failure"), "\n"); for (;;) {} } c->w = rs.w; c->h = rs.h; St st; while (fn_0105ade8(0, 0, &st) == 0) { if (st.state == 0) break; sc1(300, 141); } c->w4 = st.dm.asp; c->w8 = st.dm.scan; return 0; }
// as ._Z1fP1C 00b7c0f4
