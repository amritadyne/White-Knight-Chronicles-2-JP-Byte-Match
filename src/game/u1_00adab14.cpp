extern "C" void stub_any();
#include "wkc2.h"
#include "wkc2.h"
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
#include <ppu_intrinsics.h>
static inline u32 ld(volatile u32* p) { u32 v = *p; __isync(); return v; }
static inline bool cas(volatile u32* p, u32 o, u32 n) { do { if (__lwarx(p) != o) return false; } while (!__stwcx(p, n)); return true; }
static inline void add(volatile u32* p, int d) { u32 o; do { o = ld(p); } while (!cas(p, o, o + d)); }
extern "C" { bool fn_00c5f334(void*); bool fn_00c5eb70(void*); void fn_00adfe40(void*); void fn_00adfd88(void*); void fn_00adfcd8(void*); void fn_00ae04ec(void*); int fn_01058b08(int); void fn_00ad88bc(void*, const char*, const char*); void fn_00acaa14(void*, int, int); void fn_00ad8d6c(void*); int fn_00aca6b4(void*, int); }
struct SG_00adab14 { u32 z[2]; struct Al_00adab14* al; u32 z2[3]; u32 fl; }; extern SG_00adab14 sg __asm__("lbl_SG");
struct Al_00adab14 { virtual void v0(); virtual void v1(void*, u32, int, int); };
struct B_00adab14 { u32 z[3080]; u32 p; }; extern B_00adab14 bb __asm__("lbl_BB"); extern volatile u32 pp __asm__("lbl_PP");
void f_00adab14() { while (u32 x = ld(&bb.p)) { if (cas(&pp, x, 0)) { fn_00ae04ec((void*)x); sg.al->v1((void*)x, 0x10440102, 0, 0); } } }
// as ._Z10f_00adab14v 00adab14
