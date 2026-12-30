#include "wkc2.h"
enum Tq { U0, U1 = 40 };
struct SA { void* d; int n; }; struct HA { const struct Cl* c; void* d; int n; };
struct Mb { const char* n; const struct Cl* c; void* e; u8 ty; u8 sb; short k; u16 fl; const Cl& cl() const __asm__("fn_00c94ab0"); const Cl* cp() const __asm__("fn_00c94ab8"); Tq gq() const { return (Tq)ty; } Tq gs() const { return (Tq)sb; } int cs() const __asm__("fn_00c94ac8"); };
struct Cl { const char* nm() const __asm__("fn_00c92978"); const Cl* pa() const __asm__("fn_00c92980"); int nn() const __asm__("fn_00c92b90"); const Mb& mb(int i) const __asm__("fn_00c92b9c"); int nd() const __asm__("fn_00c92ae0"); const Mb& md(int i) const __asm__("fn_00c92b10"); int os() const __asm__("fn_00c92bb8"); };
struct Va { void* o; const Cl* c; };
struct Acc { u32 z[2]; Acc(const void* o, const Mb* m) __asm__("fn_00cd896c"); SA& sa(int i) __asm__("fn_00cd8868"); HA& ha(int i) __asm__("fn_00cd887c"); void* ad() __asm__("fn_00cd86d8"); };
struct BO { virtual ~BO() {} void operator delete(void*); }; struct RO : BO { u16 s; short r; RO() : r(1) {} virtual ~RO() {} };
struct Os : RO { void* w; Os(char* b, int n) __asm__("fn_00c9ace8"); virtual ~Os() __asm__("fn_00ca29f0"); Os& operator<<(const char* s) __asm__("fn_00ca2abc"); Os& operator<<(const void* s) __asm__("fn_00ca2c40"); };
struct Es : Os { Es(char* b, int n) __asm__("fn_00c9ace8"); virtual void e0(); };
struct Er : BO { virtual void e0(); virtual void e1(); virtual int message(int t, int id, const char* s, const char* f, int l); };
extern Er* g_err_01558b94;
struct Mp { u64 gt(const void* k, u64 d) const __asm__("fn_00cb88d8"); };
static inline void fx(Mp* r, Va& f) { if (f.o && f.c == 0) { const u64 y = r->gt(f.o, 0); f.c = (const Cl*)(u32)y; if (y == 0) { char b[512]; Es s(b, 512); s << "Can not find class pointer for an object at 0x" << f.o << ".\n" << "You will have to set manually corresponding class pointer in the variant. Otherwise you have to store metadata in the packfile."; g_err_01558b94->message(1, 0x67fde46, b, "Packfile/Binary/hkBinaryPackfileReader.cpp", 93); } } }
void wk(void* p, const Cl* c, Mp* r, int n) __asm__("xg");
void wk(void* p, const Cl* c, Mp* r, int n) { for (int i = 0; i < c->nd(); i++) { const Mb& m = c->md(i); if (m.fl & 0x400) continue; switch (m.gq()) {
 case 28: { int k = 1; if (m.cs()) k = m.cs(); const char* q = (const char*)p; for (int j = n - 1; j >= 0; j--) { Acc a(q, &m); Va* v = (Va*)a.ad(); const int w = k; for (int e = 0; e < w; e++) { if (v[e].o && v[e].c == 0) { const u64 y = r->gt(v[e].o, 0); v[e].c = (const Cl*)(u32)y; if (y == 0) { char b[512]; Es s(b, 512); s << "Can not find class pointer for an object at 0x" << v[e].o << ".\n" << "You will have to set manually corresponding class pointer in the variant. Otherwise you have to store metadata in the packfile."; g_err_01558b94->message(1, 0x67fde46, b, "Packfile/Binary/hkBinaryPackfileReader.cpp", 93); } } } q += c->os(); } break; }
 case 22: case 26: if (m.sb == 28) { const char* q = (const char*)p; for (int j = n - 1; j >= 0; j--) { Acc a(q, &m); SA& x = a.sa(0); Va* v = (Va*)x.d; const int w = x.n; for (int e = 0; e < w; e++) { if (v[e].o && v[e].c == 0) { const u64 y = r->gt(v[e].o, 0); v[e].c = (const Cl*)(u32)y; if (y == 0) { char b[512]; Es s(b, 512); s << "Can not find class pointer for an object at 0x" << v[e].o << ".\n" << "You will have to set manually corresponding class pointer in the variant. Otherwise you have to store metadata in the packfile."; g_err_01558b94->message(1, 0x67fde46, b, "Packfile/Binary/hkBinaryPackfileReader.cpp", 93); } } } q += c->os(); } } else if (m.sb == 25) { const char* q = (const char*)p; for (int j = n - 1; j >= 0; j--) { Acc a(q, &m); SA& x = a.sa(0); wk(x.d, &m.cl(), r, x.n); q += c->os(); } } break;
 case 25: { int k = 1; if (m.cs()) k = m.cs(); const char* q = (const char*)p; for (int j = n - 1; j >= 0; j--) { Acc a(q, &m); wk(a.ad(), &m.cl(), r, k); q += c->os(); } break; }
 case 27: { const char* q = (const char*)p; int j = n - 1; lx: if (j >= 0) { Acc a(q, &m); HA& x = a.ha(0); if (x.d && x.c) wk(x.d, x.c, r, x.n); q += c->os(); j--; goto lx; } break; }
 } } }
// as .xg 00cde2c8
