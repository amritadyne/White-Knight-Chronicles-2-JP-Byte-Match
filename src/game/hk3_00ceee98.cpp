#include "wkc2.h"
struct SA { char* d; int n; }; struct HA { const struct Cl* c; char* d; int n; };
enum HR { OK, FL };
enum Ty { T0, T20 = 20, T22 = 22, T23, T25 = 25, T26, T27, T28, T33 = 33 };
struct Mb { const char* n; const struct Cl* c; void* e; u8 ty; u8 sb; short k; u16 fl; u16 of; const Cl& cl() const __asm__("fn_00c94ab0"); const Cl* cp() const __asm__("fn_00c94ab8"); int cs() const __asm__("fn_00c94ac8"); Ty at() const __asm__("fn_00c94aa8"); Ty gq() const { return (Ty)ty; } Ty gs() const { return (Ty)sb; } };
struct Cl { int nd() const __asm__("fn_00c92ae0"); const Mb& md(int i) const __asm__("fn_00c92b10"); int os() const __asm__("fn_00c92bb8"); };
struct Va { void* o; const Cl* c; };
struct Pr { void* o; const Cl* c; };
struct Rr { static void rs(void* a, int n, int s) __asm__("fn_00c86700"); };
struct Ar { Pr* d; int n; int c; int cap() const { return c & 0x3fffffff; } void rsv(int k) { if (k > cap()) { const int z = cap() * 2; Rr::rs(this, k < z ? z : k, 8); } } Pr* exp(int k) { const int o = n; const int w = o + k; rsv(w); n = w; return d + o; } };
struct hkRO { virtual ~hkRO(); }; 
struct BO { virtual ~BO() {} void operator delete(void*); }; struct RO : BO { u16 s; short r; RO() : r(1) {} virtual ~RO() {} };
struct Os : RO { void* w; Os(char* b, int n) __asm__("fn_00c9ace8"); virtual ~Os() __asm__("fn_00ca29f0"); Os& operator<<(const char* s) __asm__("fn_00ca2abc"); };
struct Es : Os { Es(char* b, int n) __asm__("fn_00c9ace8"); virtual void e0(); };
struct Er : BO { virtual void e0(); virtual void e1(); virtual int message(int t, int id, const char* s, const char* f, int l); };
extern Er* g_err_01558b94;
HR xg(u32 p, const Cl* c, Ar& o) __asm__("xg");
static inline HR rl(char* d, const Cl& y, int w, Ar& o) { const int sz = y.os(); for (int e = 0; e < w; e++) { if (xg((u32)(d + e * sz), &y, o) == FL) return FL; } return OK; }
HR xg(u32 p, const Cl* c, Ar& o) { for (int i = 0; i < c->nd(); i++) { const Mb& m = c->md(i); const u32 a = (u32)p + m.of; switch (m.gq()) {
 case 1: case 2: case 3: case 4: case 5: case 6: case 7: case 8: case 9: case 10: case 11: case 12: case 13: case 14: case 15: case 16: case 17: case 18: case 19: case 21: case 24: case 29: case 30: case 31: case 32: case 33: break;
 case 20: { if (m.gs() == T25) { const int k = m.cs() ? m.cs() : 1; const Cl* const y = &m.cl(); const int w = k; Pr* const q = o.exp(w); for (int e = 0; e < w; e++) { Pr& f = q[e]; f.o = ((char**)a) + e; f.c = y; } } break; }
 case 28: { const int k = m.cs() ? m.cs() : 1; const int w = k; Pr* const q = o.exp(w); for (int e = 0; e < w; e++) { const u32 z = a + e * 8; q[e].o = (void*)z; q[e].c = ((Va*)z)->c; } break; }
 case 27: { HA* const x = (HA*)a; if (x->d && x->c) { if (rl(x->d, (*x->c), x->n, o) == FL) return FL; } break; }
 case 22: case 23: case 26: { const Ty z = m.at(); SA* const x = (SA*)a; char* const d0 = x->d; if (d0) { if (z == T20) { const int nn = x->n; const Cl* const y = &m.cl(); const int w = nn; Pr* const q = o.exp(w); for (int e = 0; e < w; e++) { Pr& f = q[e]; f.o = ((char**)d0) + e; f.c = y; } } else if (z == T25) { const int nn = x->n; const Cl& yy = m.cl(); if (rl(d0, yy, nn, o) == FL) return FL; } else if (z == T28) { const int w = x->n; Pr* const q = o.exp(w); for (int e = 0; e < w; e++) { char* const z = (char*)((Va*)d0) + e * 8; q[e].o = z; q[e].c = ((Va*)z)->c; } } } break; }
 case 25: { const Cl& yy = m.cl(); const int k = m.cs() ? m.cs() : 1; if (rl((char*)a, yy, k, o) == FL) return FL; break; }
 default: { char b[512]; Es s(b, 512); s << "Unknown class member found during write of data."; if (g_err_01558b94->message(3, 0x641e3e03, b, "Util/hkObjectInspector.cpp", 256)) __asm__ volatile("tw 31,1,1"); return FL; }
 } } return OK; }
// as .xg 00ceee98
