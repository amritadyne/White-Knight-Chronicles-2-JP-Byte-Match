extern "C" void stub_any();
#include "wkc2.h"
extern "C" { void fn_00b2decc(void*); void fn_00b2df78(void*); void fn_00b2e380(void*, u32); void fn_00b2f4a0(void*); void fn_00b2e6fc(void*); void* fn_00b2e4dc(u32, u32); void* fn_00b2e000(u32); void fn_00b2dfdc(void*, u32); void fn_00bc8580(void*, const void*, u32) throw(); int fn_00bc8710(const char*) throw(); void fn_00bc87a0(char*, const char*) throw(); }
struct stub_C { int rc; stub_C(); virtual ~stub_C(); void* operator new(unsigned int n) { return fn_00b2e000(n); } void operator delete(void* p, unsigned int n) { fn_00b2dfdc(p, n); } };
struct Rx;
struct Op { Rx* p; Op(Rx* q) : p(q) { if (p) fn_00b2df78(p); } Op() : p(0) {} Op(const Op& o) : p(o.p) { if (p) fn_00b2df78(p); } ~Op() { if (p) { fn_00b2decc(p); p = 0; } } Op& operator=(const Op& o) { if (this != &o) { if (p) { fn_00b2decc(p); p = 0; } p = o.p; if (p) fn_00b2df78(p); } return *this; } };
struct Of { void* p; int n; Of(const Of& o) : p(o.p) { if (p) fn_00b2e6fc(p); n = o.n; } ~Of() { if (p) { fn_00b2f4a0(p); p = 0; } } };
template <class T> struct Ar { u32 cap; u32 n; T* d; Ar() : cap(0), n(0), d(0) {} ~Ar() { if (d) { for (u32 i = 0; i < n; i++) d[i].~T(); fn_00b2e380(d, cap * sizeof(T)); d = 0; cap = 0; n = 0; } } T& operator[](int i) { return d[i]; } };
template <class T> struct Pn { T* p; u32 n; Pn() : p(0), n(0) {} ~Pn() { clr(); } void clr() { if (p) fn_00b2e380(p, n * sizeof(T)); p = 0; n = 0; } void rs(u32 m) { if (m == n) return; if (p) fn_00b2e380(p, n * sizeof(T)); p = 0; n = 0; if (m) { p = (T*)fn_00b2e4dc(m * sizeof(T), 16); n = m; } } T& operator[](int i) { return p[i]; } };
template <int K> struct Kt { char c[K]; };
struct Bf { void set(char* q, u32 m) { clr(); p = q; n = m; } void clr() { char* z = p; u32 y = n; if (z && y) fn_00b2e380(z, y); } void asg(const char* s) { u32 m; char* q = dup(s, m); if (q) set(q, m); } u32 n; char* p; Bf() : n(0), p(0) {} static char* dup(const char* s, u32& n) { if (!s) return 0; int m = fn_00bc8710(s) + 1; char* q = (char*)fn_00b2e4dc(m, 8); if (!q) return 0; n = m; fn_00bc87a0(q, s); return q; } Bf(const char* s) : n(0) { p = dup(s, n); } ~Bf() { char* q = p; u32 m = n; if (q && m) fn_00b2e380(q, m); p = 0; n = 0; } };
struct Rd { virtual void v0(); virtual void v1(); virtual void v2(); virtual bool nx(int); virtual void en(); virtual void lv(); virtual int kd(); virtual int v7(); virtual int v8(); virtual int v9(); virtual int v10(); virtual int v11(); virtual int v12(); virtual int v13(); virtual const char* st(); virtual int v15(); virtual int v16(void*, int); virtual int v17(); virtual const void* v18(u32); virtual const char* v19(u32); };
extern "C" { bool fn_00ae4d4c(Rd*, u16*, u16*, u16*); void fn_00ae4e2c(Rd*, u32); bool fn_00ae4ec4(Rd*, int*, u32, u16, u16); bool fn_00ae5020(Rd*, float*, u32, u16, u16); bool fn_00ae3b08(Rd*, int*, u16, u16); }
extern "C" bool fn_00ae3b08(Rd*, int*, u16, u16);
struct Pm { u16 ty, sz; void* dt() { return this + 1; } }; struct Sb { u16 a : 8, b : 8; }; template <class T> struct Pt { u16 ty, sz; T v; Pt() {} Pt(u16 t, const T& x) : ty(t), sz(sizeof(T)) { __builtin_memcpy(&v, &x, sizeof(T)); } }; inline void* operator new(unsigned int, void* p) throw() { return p; } struct St { u8 a, b; }; struct Nd { u32 f0, f4, f8; u32 cnt; void* pm; Nd* next; }; struct Su { union { u16 w; struct { u8 a, b; }; }; };
struct Hd { int f0; int cnt; Nd* head; };
struct Tt { char x[40]; char* base; u32 cap; u32 used; Hd* hd; Nd* cur; char* al(u32 n) { char* p = 0; u32 e = used + n; if (e < cap) { p = base + used; used = e; } return p; } template <class T> Pt<T>* get(u16 ty) { Pt<T>* p = (Pt<T>*)al(8); cur->cnt++; p->ty = ty; p->sz = sizeof(T); return p; } template <class T> void put(u16 ty, T v) { Pt<T>* p = (Pt<T>*)al(sizeof(Pt<u32>)); cur->cnt++; p->ty = ty; p->sz = sizeof(T); __builtin_memcpy(&p->v, &v, sizeof(T)); } template <class T> void putr(u16 ty, const T& v) { Pt<T>* p = (Pt<T>*)al(sizeof(Pt<u32>)); cur->cnt++; p->ty = ty; p->sz = sizeof(T); __builtin_memcpy(&p->v, &v, sizeof(T)); } };
static inline u32 mp(u32 v) { switch (v) { case 0: return 0; case 1: return 1; case 2: return 2; case 3: return 3; case 4: return 4; case 5: return 5; case 6: return 6; } return 7; }
static inline u32 cv(u32 v) { u32 m = 0; if (v & 1) m |= 2; if (v & 2) m |= 4; if (v & 4) m |= 8; if (v & 8) m |= 1; return m; }
static inline void fin(Tt* t, u32 fc, u32 rf) { Su s; s.b = rf; s.a = mp(fc); t->put<Su>(12, s); }
static inline Su mk(u32 fc, u32 rf) { Su s; s.b = rf; s.a = mp(fc); return s; }
void f(Tt* t, Rd* r) { t->cur->cnt = 0; t->cur->pm = t->al(0); bool hs = false; u32 fc = 7; u32 rf = 0; { u16 x, b, k; while (fn_00ae4d4c(r, &k, &x, &b)) { switch (k) {
case 4: { int v; if (fn_00ae4ec4(r, &v, 1, x, b)) { switch ((u32)v) { case 0: t->put<u8>(7, 0); break; case 1: t->put<u8>(7, 1); t->put<u8>(8, 5); break; case 2: t->put<u8>(7, 1); t->put<u8>(8, 4); break; } } break; }
case 5: { int v; if (fn_00ae3b08(r, &v, x, b)) t->put<u8>(4, v); break; }
case 7: { int v; if (fn_00ae4ec4(r, &v, 1, x, b)) { fc = v; hs = true; } break; }
case 6: { int v; if (fn_00ae3b08(r, &v, x, b)) t->put<u8>(1, v); break; }
case 8: { int v; if (fn_00ae4ec4(r, &v, 1, x, b)) { rf = v; hs = true; } break; }
case 9: { int v; if (fn_00ae4ec4(r, &v, 1, x, b)) { u8 m = 0; if (v & 1) m |= 2; if (v & 2) m |= 4; if (v & 4) m |= 8; if (v & 8) m |= 1; t->put<u8>(5, m); } break; }
case 10: { int v; if (fn_00ae3b08(r, &v, x, b)) t->put<u8>(2, v); break; }
case 11: { int v; if (fn_00ae4ec4(r, &v, 1, x, b)) t->put<u8>(3, mp(v)); break; }
case 12: { int v; if (fn_00ae3b08(r, &v, x, b)) t->put<u8>(6, v); break; }
default: fn_00ae4e2c(r, b); break; } } } if (hs) { Su s; s.b = rf; s.a = mp(fc); t->put<Su>(12, s); } }
// as ._Z1fP2TtP2Rd 00b5f340
