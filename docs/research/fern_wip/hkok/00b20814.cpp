extern "C" void stub_any();
#include "wkc2.h"
extern "C" { void fn_00b2decc(void*); void fn_00b2df78(void*); void fn_00b2e380(void*, u32); void fn_00b2f4a0(void*); void fn_00b2e6fc(void*); void* fn_00b2e4dc(u32, u32); void* fn_00b2e000(u32); void fn_00b2dfdc(void*, u32); void fn_00bc8580(void*, const void*, u32) throw(); int fn_00bc8710(const char*) throw(); void fn_00bc87a0(char*, const char*) throw(); }
struct stub_C { int rc; stub_C(); virtual ~stub_C(); void* operator new(unsigned int n) { return fn_00b2e000(n); } void operator delete(void* p, unsigned int n) { fn_00b2dfdc(p, n); } };
struct Rx;
struct Op { Rx* p; Op(Rx* q) : p(q) { if (p) fn_00b2df78(p); } Op() : p(0) {} Op(const Op& o) : p(o.p) { if (p) fn_00b2df78(p); } ~Op() { if (p) { fn_00b2decc(p); p = 0; } } Op& operator=(const Op& o) { if (this != &o) { if (p) { fn_00b2decc(p); p = 0; } p = o.p; if (p) fn_00b2df78(p); } return *this; } };
struct Of { void* p; int n; Of(const Of& o) : p(o.p) { if (p) fn_00b2e6fc(p); n = o.n; } ~Of() { if (p) { fn_00b2f4a0(p); p = 0; } } };
struct Ob; template <class T> struct Ar { u32 cap; u32 n; T* d; Ar() : cap(0), n(0), d(0) {} ~Ar() { if (d) { for (u32 i = 0; i < n; i++) d[i].~T(); fn_00b2e380(d, cap * sizeof(T)); d = 0; cap = 0; n = 0; } } T& operator[](int i) { return d[i]; } };
template <class T> struct Pn { T* p; u32 n; Pn() : p(0), n(0) {} ~Pn() { clr(); } void clr() { if (p) fn_00b2e380(p, n * sizeof(T)); p = 0; n = 0; } void rs(u32 m) { if (m == n) return; if (p) fn_00b2e380(p, n * sizeof(T)); p = 0; n = 0; if (m) { p = (T*)fn_00b2e4dc(m * sizeof(T), 16); n = m; } } T& operator[](int i) { return p[i]; } };
template <int K> struct Kt { char c[K]; };
struct Bf { void set(char* q, u32 m) { clr(); p = q; n = m; } void clr() { char* z = p; u32 y = n; if (z && y) fn_00b2e380(z, y); } void asg(const char* s) { u32 m; char* q = dup(s, m); if (q) set(q, m); } u32 n; char* p; Bf() : n(0), p(0) {} static char* dup(const char* s, u32& n) { if (!s) return 0; int m = fn_00bc8710(s) + 1; char* q = (char*)fn_00b2e4dc(m, 8); if (!q) return 0; n = m; fn_00bc87a0(q, s); return q; } Bf(const char* s) : n(0) { p = dup(s, n); } ~Bf() { char* q = p; u32 m = n; if (q && m) fn_00b2e380(q, m); p = 0; n = 0; } };
typedef __attribute__((altivec(vector__))) float Qd;
struct Vx { Qd q; Vx() {} void z() { q = (Qd)__builtin_altivec_vxor((__attribute__((altivec(vector__))) int)q, (__attribute__((altivec(vector__))) int)q); } void z2() { Qd k = {0, 0, 0, 0}; q = k; } };
struct Rd { virtual void v0(); virtual void v1(); virtual void v2(); virtual bool nx(int); virtual void en(); virtual void lv(); virtual int kd(); virtual int v7(); virtual int v8(); virtual int v9(); virtual int v10(); virtual int v11(); virtual int v12(); virtual int v13(); virtual const char* st(); virtual int v15(); virtual int v16(void*, int); virtual int v17(); };
extern "C" { bool fn_00ae4d4c(Rd*, u16*, u16*, u16*); void fn_00ae4e2c(Rd*, u32); bool fn_00ae4ec4(Rd*, int*, u32, u16, u16); bool fn_00ae5020(Rd*, float*, u32, u16, u16); bool fn_00ae3b08(Rd*, int*, u16, u16); }
extern "C" { int fn_00b2e154(); int fn_00b558c0(void*); void fn_00b0b6d4(void*, void*); void fn_00b0b608(void*, void*); void fn_00b0b7a0(void*, void*); extern void* gp_01550c04; }
extern "C" { static __attribute__((noinline)) void fn_00b15e24(const char* a) { __asm__ volatile ("" : : "r"(a) : "memory"); stub_any(); } }
extern "C" { static __attribute__((noinline)) void* fn_00b1909c(void* a, Rd* b) { __asm__ volatile ("" : : "r"(a), "r"(b) : "memory"); stub_any(); return 0; } }
extern "C" { static __attribute__((noinline)) void* fn_00b1bb3c(void* a, Rd* b) { __asm__ volatile ("" : : "r"(a), "r"(b) : "memory"); stub_any(); return 0; } }
extern "C" { static __attribute__((noinline)) void fn_00b1ee08(void* a, Rd* b, void* c, u32 d, u32 e) { __asm__ volatile ("" : : "r"(a), "r"(b), "r"(c), "r"(d), "r"(e) : "memory"); stub_any(); } }
extern "C" bool fn_00ae3b08(Rd*, int*, u16, u16);
struct stub_M { stub_M(); u8 b; };
struct Bd { Vx a, b; Bd() { a.z2(); b.z2(); } };
struct A0 : stub_C { Bf b; A0() {} virtual ~A0() {} };
struct B0 : A0 { B0() {} virtual ~B0() {} };
struct Xb : B0 { Ar<Op> a; Xb() {} virtual ~Xb(); void* operator new(unsigned int n) { return fn_00b2e000(n); } void operator delete(void* p, unsigned int n) { fn_00b2dfdc(p, n); } };
struct Ob : B0 { stub_M m; Op n, c, d; Ar<Op> a32; Ar<int> a44; int pad[2]; Bd bd; int f96, f100; int q[2]; Ob() {} virtual ~Ob(); void* operator new(unsigned int n) { return fn_00b2e000(n); } void operator delete(void* p, unsigned int n) { fn_00b2dfdc(p, n); } };
void* f(void* t, Rd* r) { int t0 = fn_00b2e154(); int t1 = fn_00b558c0(gp_01550c04); Ob* o = new Ob; o->b.asg(r->st()); fn_00b0b6d4(o, new Xb); r->en(); while (r->nx(0)) { switch (r->kd()) { case 1: case 32: break; case 2: fn_00b0b608(o, fn_00b1909c(t, r)); break; case 4: fn_00b1ee08(t, r, o, (u32)-1, 0); break; case 42: { u16 k, x, b; while (fn_00ae4d4c(r, &k, &x, &b)) { switch (k) { case 1: { int v; if (fn_00ae3b08(r, &v, x, b)) o->m.b = v != 0; break; } default: fn_00ae4e2c(r, b); break; } } break; } case 46: fn_00b0b7a0(o, fn_00b1bb3c(t, r)); break; default: fn_00b15e24("unknown block in MDS block"); break; } } r->lv(); o->f96 = fn_00b2e154() - t0; o->f100 = fn_00b558c0(gp_01550c04) - t1; return o; }
// as ._Z1fPvP2Rd 00b20814
