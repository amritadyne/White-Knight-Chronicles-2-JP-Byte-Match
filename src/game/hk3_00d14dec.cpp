#include "wkc2.h"
extern "C" { void fn_00c86700(void* a, int n, int s); char* fn_00c86d7c(const char* s, int c); void* fn_00c86d2c(void* d, const void* s, int n); }
template<class T> struct Ar { T* d; int n; int c; int cp() const { return c & 0x3fffffff; } int gs() const { return n; } T& operator[](int i) { return d[i]; } const T& operator[](int i) const { return d[i]; }
 void cl() { n = 0; } void pop() { n--; } T& eo() { const int k = n; n = k + 1; return d[k]; }
 void rs(int k) { if (cp() < k) { const int z = cp() * 2; fn_00c86700(this, k < z ? z : k, sizeof(T)); } } };
struct Osb { virtual ~Osb() __asm__("fn_00ca29f0"); u32 a, b; };
struct Oss : Osb { Oss(char* p, int n) __asm__("fn_00c9ace8"); virtual ~Oss() {} Oss& operator<<(const char*) __asm__("fn_00ca2abc"); };
struct Er { virtual ~Er(); virtual void v2(); virtual void v3(); virtual int ms(int t, int id, const char* b, const char* f, int l); };
extern Er* g_01558b94;
struct Cl; struct Mb { const char* n; const Cl* c; u32 z; u8 ty; u8 st; u16 y; u16 fl; u16 of; const Cl& gc() const __asm__("fn_00c94ab8"); };
struct Cl { const Mb* gm(const char* n) const __asm__("fn_00c93460"); };
struct Ac { void* p; const Mb* m; Ac() {} Ac(void* p, const Mb* m) __asm__("fn_00cd896c"); };
struct Lk { const char* n; const char* id; u32 z; };
struct Le { const char* n; const char* id; Ac a; };
struct Hd { u32 z[2]; void* ob; const Cl* cl; u32 y[2]; Ar<Lk> l; void go(Ar<Le>& o) const __asm__("xg"); };
void Hd::go(Ar<Le>& o) const {
 o.cl(); o.rs(l.gs());
 for (int i = 0; i < l.gs(); i++) {
  Le& e = o.eo(); const char* nm = l[i].n; char* p = (char*)ob; const Cl* c = cl; const Mb* m; char bf[512]; for (;;) { const char* dt; dt = fn_00c86d7c(nm, 46); if (!dt) { m = c->gm(nm); break; } const int k = dt - nm; fn_00c86d2c(bf, nm, k); bf[k] = 0; nm += k + 1; m = c->gm(bf); if (!m) break; if (m->ty != 25) { { char b[512]; Oss os(b, 512); os << "Member is not of type struct : " << bf; g_01558b94->ms(1, 0xf032edfe, b, "ResourceDatabase/hkResourceHandle.cpp", 199); } m = 0; break; } c = &m->gc(); p += m->of; } if (m) { e.n = nm; e.a = Ac(p, m); e.id = l[i].id; } else { o.pop(); { char b[512]; Oss os(b, 512); os << "Cannot find member : " << nm; g_01558b94->ms(1, 0xf032edf1, b, "ResourceDatabase/hkResourceHandle.cpp", 217); } } } }
// as .xg 00d14dec
