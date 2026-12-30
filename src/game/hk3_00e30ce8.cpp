#include "wkc2.h"
#include <altivec.h>
#include "wkc2_lock.h"
extern HkLock g_list;
struct Nd : LockNode { Nd(int s, LockBase* o) { spin = s; next = 0; prev = 0; g_list.lock(); prev = g_list.node.prev; if (prev) prev->node.next = o; g_list.node.prev = o; next = &g_list; g_list.unlock(); } };
struct Cs { int kind; int depth; u64 owner; char mutex[24]; LockBase* self; Nd node; Cs(int s) : node(s, (LockBase*)this) { LockAttr t; t.recursive = 32; t.shared = 0; t.protocol = 2; if (fn_0105afe8(mutex, &t) == 0) { owner = -1; fn_01057a68(this); self = (LockBase*)this; } } ~Cs(); };
template<class T> struct Ar { T* d; int n; int c; Ar() : d(0), n(0), c(0x80000000) {} ~Ar(); };
struct S1;
struct A1 { virtual ~A1(); virtual void a(); S1* s; A1() : s(0) {} }; struct A2 { virtual ~A2(); virtual void a(); Cs* s; A2() : s(0) {} }; struct A3 { virtual ~A3(); virtual void a(); Cs* s; A3() : s(0) {} };
struct LL { u8 z[100]; }; struct Ds { u32 z[9]; A1* f36; A2* f40; A3* f44; u32 z1[5]; A2* f68; A2* f72; A3* f76; u32 z2[5]; A3* f100; A3* f104; A3* f108; };
struct Wd { u8 z[84]; u32 lk; u8 z1[8]; Ds* ds; };
struct S0 { virtual void v0(); u32 a[2]; Wd* w; u32 b[16]; S0(Wd* w) __asm__("fn_00edf168"); virtual ~S0(); };
struct J { u32 a; J() __asm__("fn_00e05558"); }; struct Q { u32 a[6]; Q(int x, int y) __asm__("fn_01056d24"); };
extern "C" void fn_00e880b8(u32 t, int n);
struct S1 : S0 { A1 l1; A2 l2; A3 l3; bool m104; Ar<u32> a1; Cs c1; Ar<u32> a2; Cs c2; J j; Q q; int m276; u8 z[40]; Cs c3; u32 y2[2]; Cs c4; S1(Wd* w); virtual ~S1(); };
// Functions ahead of it in the file decide a register choice.
extern "C" float stub_00e30ce8_0() { return 0.5f; }
extern "C" float stub_00e30ce8_1() { return 1.5f; }
extern "C" float stub_00e30ce8_2() { return 2.5f; }
extern "C" float stub_00e30ce8_3() { return 3.5f; }
S1::S1(Wd* x) : S0(x), c1(4000), c2(4000), q(0, 10), c3(4000), c4(4000) { m276 = 0; m104 = false; fn_00e880b8(w->lk, 10000); l1.s = this; l2.s = &c4; x->ds->f36 = &l1; x->ds->f68 = &l2; x->ds->f40 = &l2; x->ds->f72 = &l2; l3.s = &c4; x->ds->f44 = &l3; x->ds->f100 = &l3; x->ds->f76 = &l3; x->ds->f104 = &l3; x->ds->f108 = &l3; }
// as ._ZN2S1C2EP2Wd 00e30ce8
// as ._ZN2S1C1EP2Wd 00e31394
