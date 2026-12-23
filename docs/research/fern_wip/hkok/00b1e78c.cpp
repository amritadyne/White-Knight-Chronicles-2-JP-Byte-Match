extern "C" void stub_any();
extern "C" void stub_any();
#include "wkc2.h"
extern "C" { void fn_00b2decc(void*); void fn_00b2df78(void*); void fn_00b2e380(void*, u32); void fn_00b2f4a0(void*); void fn_00b2e6fc(void*); void* fn_00b2e4dc(u32, u32); void* fn_00b2e000(u32); void fn_00b2dfdc(void*, u32); void fn_00bc8580(void*, const void*, u32) throw(); int fn_00bc8710(const char*) throw(); void fn_00bc87a0(char*, const char*) throw(); }
struct stub_C { int rc; stub_C(); virtual ~stub_C(); void* operator new(unsigned int n) { return fn_00b2e000(n); } void operator delete(void* p, unsigned int n) { fn_00b2dfdc(p, n); } };
struct Rx;
struct Op { Rx* p; Op(Rx* q) : p(q) { if (p) fn_00b2df78(p); } Op() : p(0) {} Op(const Op& o) : p(o.p) { if (p) fn_00b2df78(p); } ~Op() { if (p) { fn_00b2decc(p); p = 0; } } Op& operator=(const Op& o) { if (this != &o) { if (p) { fn_00b2decc(p); p = 0; } p = o.p; if (p) fn_00b2df78(p); } return *this; } };
struct Of { void* p; int n; Of(const Of& o) : p(o.p) { if (p) fn_00b2e6fc(p); n = o.n; } ~Of() { if (p) { fn_00b2f4a0(p); p = 0; } } };
template <class T> struct Ar { u32 cap; u32 n; T* d; Ar() { cap = 0; n = 0; d = 0; } ~Ar() { if (d) { for (u32 i = 0; i < n; i++) d[i].~T(); fn_00b2e380(d, cap * sizeof(T)); d = 0; cap = 0; n = 0; } } T& operator[](int i) { return d[i]; } };
template <class T> struct Pn { T* p; u32 n; Pn() : p(0), n(0) {} ~Pn() { clr(); } void clr() { if (p) fn_00b2e380(p, n * sizeof(T)); p = 0; n = 0; } void rs(u32 m) { if (m == n) return; if (p) fn_00b2e380(p, n * sizeof(T)); p = 0; n = 0; if (m) { p = (T*)fn_00b2e4dc(m * sizeof(T), 16); n = m; } } T& operator[](int i) { return p[i]; } };
template <int K> struct Kt { char c[K]; };
struct Bf { void set(char* q, u32 m) { clr(); p = q; n = m; } void clr() { char* z = p; u32 y = n; if (z && y) fn_00b2e380(z, y); } void asg(const char* s) { if (s) { u32 m = fn_00bc8710(s) + 1; char* q = (char*)fn_00b2e4dc(m, 8); if (q) { fn_00bc87a0(q, s); set(q, m); } } } u32 n; char* p; Bf() : n(0), p(0) {} static char* dup(const char* s, u32& n) { if (!s) return 0; int m = fn_00bc8710(s) + 1; char* q = (char*)fn_00b2e4dc(m, 8); if (!q) return 0; n = m; fn_00bc87a0(q, s); return q; } Bf(const char* s) : n(0) { p = dup(s, n); } ~Bf() { char* q = p; u32 m = n; if (q && m) fn_00b2e380(q, m); p = 0; n = 0; } };
typedef __attribute__((altivec(vector__))) float Qd;
struct Vx { Qd q; Vx() {} void z() { q = (Qd)__builtin_altivec_vxor((__attribute__((altivec(vector__))) int)q, (__attribute__((altivec(vector__))) int)q); } void z2() { Qd k = {0, 0, 0, 0}; q = k; } };
enum Ek { E0, E99 = 99 };
struct Rd { virtual void v0(); virtual void v1(); virtual void v2(); virtual bool nx(int); virtual void en(); virtual void lv(); virtual u32 kd(); virtual int v7(); virtual int v8(); virtual int v9(); virtual int v10(); virtual int v11(); virtual int v12(); virtual int v13(); virtual const char* st(); virtual int v15(); virtual int v16(void*, int); virtual int v17(); };
struct Bd { Vx a, b; Bd() { a.z2(); b.z2(); } void cp(const Bd& o) { a = o.a; b = o.b; } };
struct Y0 : stub_C { Y0() {} virtual ~Y0(); };
struct Yb : Y0 { Bf b; Ar<int> a16; Ar<Bf> a28; Ar<Op> a40; Ar<Kt<12> > a52; Ar<Kt<20> > a64; Ar<float> a76; Bd bd; Yb() {}  void* operator new(unsigned int n) { return fn_00b2e000(n); } void operator delete(void* p, unsigned int n) { fn_00b2dfdc(p, n); } };
struct A0 : stub_C { Bf b; A0() {} virtual ~A0() {} };
struct B0 : A0 { B0() {} virtual ~B0() {} };
struct Ob : B0 { u32 f16; struct Az { Ar<Rx*> a; } a20; Bd bd; void sb(const Bd& z) { bd = z; } Ob(u32 i) { f16 = i; } virtual ~Ob(); void* operator new(unsigned int n) { return fn_00b2e000(n); } void operator delete(void* p, unsigned int n) { fn_00b2dfdc(p, n); } };
struct D1 { char x[12]; const char* nm; }; struct D2 { char x[24]; D1** v; }; struct Mz { char x[28]; D2* d; };
extern "C" { static __attribute__((noinline)) Rx* fn_00b172ac(void* a, Rd* b) { __asm__ volatile ("" : : "r"(a), "r"(b) : "memory"); stub_any(); return 0; } }
extern "C" { static __attribute__((noinline)) void fn_00b197f0(void* a, Rd* b, void* c) { __asm__ volatile ("" : : "r"(a), "r"(b), "r"(c) : "memory"); stub_any(); } }
extern "C" { static __attribute__((noinline)) void fn_00b17b78(void* a, Rd* b, void* c) { __asm__ volatile ("" : : "r"(a), "r"(b), "r"(c) : "memory"); stub_any(); } }
extern "C" { void fn_00b0bad0(Mz*, void*); void fn_00c6eb6c(void*, const Op&); void fn_00c6ed08(void*, const Op&); void fn_00b0b198(void*); void fn_00c6fc38(void*, const void*); }
void f(void* t, Rd* r, Mz* m, u32 i) { Ob* o = new Ob(i); o->b.asg(m->d->v[i]->nm); fn_00b0bad0(m, o); Yb* cur = new Yb; Op h((Rx*)cur); Op g; r->en(); while (r->nx(0)) { switch (r->kd()) { case 12: g = Op(fn_00b172ac(t, r)); break; case 15: { Yb* y = new Yb; fn_00c6fc38(&y->a16, &cur->a16); { Op z(g); fn_00c6ed08(&y->a40, z); } fn_00c6eb6c(&o->a20, Op((Rx*)y)); fn_00b0b198(y); o->bd.cp(y->bd); fn_00b197f0(t, r, y); break; } case 30: fn_00b17b78(t, r, cur); break; } } r->lv(); }
// as ._Z1fPvP2RdP2Mzj 00b1e78c
