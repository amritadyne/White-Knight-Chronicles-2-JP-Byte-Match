#include "wkc2.h"
extern "C" void stub_any();
struct M { u64 z[5]; }; struct RW { u32 z[6]; }; extern "C" { extern char lbl_01366018[]; } struct Al { virtual void v0(); }; struct SG { u32 z[2]; Al* al; }; extern SG sg __asm__("lbl_0141c5d8");
struct E { u8 z[532]; };
struct B { u32 c, u; void* p; B* nx; B* pv; void ini(void* d, u32 n) { c = n; u = 0; p = d; nx = 0; pv = 0; } };
struct A { Al* al; u32 tag; E* v; u8 inl[2128]; E* b; u32 cap; u32 n; A(Al* a, u32 t) : al(a), tag(t) { v = (E*)inl; b = (E*)inl; cap = 4; n = 0; } };
struct R { Al* al; B* hd; u32 tag; u32 cap; u32 used; B b0; u8 inl[16]; R(Al* a, u32 t) : al(a), tag(t) { hd = (B*)((u32)this + 20); cap = 4; used = 0; hd->ini(inl, 4); } };
struct T; extern "C" void fn_00ac8550(void*, const char*, void*);
extern "C" void fn_00ae022c(RW*, const char*);
extern "C" void fn_00ae2454(void*, Al*, u32, int);
struct Q { u64 z[3]; Q(Al* a, u32 t) { fn_00ae2454(this, a, t, 0); } };
struct Bs { u32 vt; u32 z[37]; Bs(void* o) { fn_00ac8550(this, "overlay", o); } };
struct Bt : Bs { Bt(void* o) : Bs(o) { vt = (u32)lbl_01366018; } };
struct RL : RW { RL(const char* s) { fn_00ae022c(this, s); } };
struct T : Bt { RL rw; A a; u8 f1; u8 z1[255]; R r; Q q; bool f2; T(void* o); };
T::T(void* o) : Bt(o), rw("overlay_rwlock"), a(sg.al, 0x100f0102), r(sg.al, 0x100f0002), q(sg.al, 0x101c0000) { f1 = 0; f2 = 0; }
// as ._ZN1TC1EPv 00acb738