// flags: -O2
#include "wkc2.h"
extern "C" void stub_any();
struct M_00acb620 { u64 z[5]; }; struct RW_00acb620 { u32 z[6]; }; extern "C" { extern char lbl_01366018[]; } struct Al_00acb620 { virtual void v0(); }; struct SG_00acb620 { u32 z[2]; Al_00acb620* al; }; extern SG_00acb620 sg __asm__("lbl_0141c5d8");
struct E_00acb620 { u8 z[532]; };
struct B_00acb620 { u32 c, u; void* p; B_00acb620* nx; B_00acb620* pv; void ini(void* d, u32 n) { c = n; u = 0; p = d; nx = 0; pv = 0; } };
struct A_00acb620 { Al_00acb620* al; u32 tag; E_00acb620* v; u8 inl[2128]; E_00acb620* b; u32 cap; u32 n; A_00acb620(Al_00acb620* a, u32 t) : al(a), tag(t) { v = (E_00acb620*)inl; b = (E_00acb620*)inl; cap = 4; n = 0; } };
struct R_00acb620 { Al_00acb620* al; B_00acb620* hd; u32 tag; u32 cap; u32 used; B_00acb620 b0; u8 inl[16]; R_00acb620(Al_00acb620* a, u32 t) : al(a), tag(t) { hd = (B_00acb620*)((u32)this + 20); cap = 4; used = 0; hd->ini(inl, 4); } };
struct T_00acb620; extern "C" void fn_00ac8550(void*, const char*, void*);
extern "C" void fn_00ae022c(RW_00acb620*, const char*);
extern "C" void fn_00ae2454(void*, Al_00acb620*, u32, int);
struct Q_00acb620 { u64 z[3]; Q_00acb620(Al_00acb620* a, u32 t) { fn_00ae2454(this, a, t, 0); } };
struct Bs_00acb620 { u32 vt; u32 z[37]; Bs_00acb620(void* o) { fn_00ac8550(this, "overlay", o); } };
struct Bt_00acb620 : Bs_00acb620 { Bt_00acb620(void* o) : Bs_00acb620(o) { vt = (u32)lbl_01366018; } };
struct RL_00acb620 : RW_00acb620 { RL_00acb620(const char* s) { fn_00ae022c(this, s); } };
struct T_00acb620 : Bt_00acb620 { RL_00acb620 rw; A_00acb620 a; u8 f1; u8 z1[255]; R_00acb620 r; Q_00acb620 q; bool f2; T_00acb620(void* o); };
T_00acb620::T_00acb620(void* o) : Bt_00acb620(o), rw("overlay_rwlock"), a(sg.al, 0x100f0102), r(sg.al, 0x100f0002), q(r.al, 0x101c0000) { f1 = 0; f2 = 0; }
