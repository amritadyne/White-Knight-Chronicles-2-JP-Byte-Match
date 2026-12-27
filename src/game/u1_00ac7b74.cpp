#include "wkc2.h"
#include <ppu_intrinsics.h>
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
#include <ppu_intrinsics.h>
static inline u32 ld(volatile u32* p) { u32 v = *p; __isync(); return v; }
static inline bool cas(volatile u32* p, u32 o, u32 n) { u32 r; do { r = __lwarx(p); if (r != o) break; } while (!__stwcx(p, n)); return r == o; }
static inline u32 casr(volatile u32* p, u32 o, u32 n) { u32 r; do { r = __lwarx(p); if (r != o) break; } while (!__stwcx(p, n)); return r; }
static inline int casi(volatile u32* p, u32 o, u32 n) { do { u32 r = __lwarx(p); if (r != o) return (int)r; } while (!__stwcx(p, n)); return (int)o; }
static inline void add(volatile u32* p, int d) { u32 o; do { o = ld(p); } while (unlikely(!cas(p, o, o + d))); }
static inline void orf(volatile u32* p, u32 f) { u32 o; do { o = ld(p); } while (unlikely(!cas(p, o, o | f))); }
extern "C" void stub_any();

struct Df_00ac7b74 { u32 a[5]; }; struct Pm_00ac7b74 { u32 sz; u32 vr; void* al; u16 mx; void* cp; u32 z20[2]; Df_00ac7b74 d28; Df_00ac7b74 d48; bool lg; }; struct SG_00ac7b74 { Pm_00ac7b74 p; u32 z[7]; Df_00ac7b74 e100; Df_00ac7b74 e120; };
struct SG2_00ac7b74 { u32 sz; u32 vr; void* al; u16 mx; void* cp; u32 z20[2]; Df_00ac7b74 d28; Df_00ac7b74 d48; bool lg; u32 z[7]; Df_00ac7b74 e100; Df_00ac7b74 e120; }; static SG2_00ac7b74 sg = { 68, 0x01324000 }; extern bool ini __asm__("lbl_0153d200"); extern u32 dc[] __asm__("lbl_013ef690");
extern "C" { void fn_00adea8c(const char*, ...); void fn_00ae07d8(); void fn_00aca0c8(void*, void*); void fn_00ac8978(); void* fn_00bc8580(void*, const void*, u32); }
static inline void cl(u16* p) { if (*p == 0 || *p > 256) *p = 256; }
static inline void cl2(u16& p) { if (p == 0 || p > 256) p = 256; }
static inline bool ck(const Pm_00ac7b74* p) { return p->vr != 0x01324000 || p->sz != 68; }

void f_00ac7b74(const Pm_00ac7b74* p) { if (likely(!ini) && likely(p->al != 0)) { u32 sz = p->sz, vr = p->vr; if (vr != 0x01324000) { fn_00adea8c("FIOSInit: invalid version/size in parameters! Header may not match the compiled library. Initialization failed.\n"); return; } if (sz != 68) { fn_00adea8c("FIOSInit: invalid version/size in parameters! Header may not match the compiled library. Initialization failed.\n"); return; } fn_00bc8580(&sg, p, 68); if ((u16)(sg.mx - 1) >= 256) sg.mx = 256; if (unlikely(sg.mx & 1)) sg.mx++; if (sg.cp == 0) sg.cp = dc; const Df_00ac7b74* a[2] = { &sg.e100, &sg.e120 }; Df_00ac7b74* b[2] = { &sg.d28, &sg.d48 }; for (int i = 0; i < 2; i++) for (int j = 0; j < 5; j++) if (((u32*)b[i])[j] == 0) ((u32*)b[i])[j] = ((const u32*)a[i])[j]; fn_00ae07d8(); fn_00aca0c8(0, 0); fn_00ac8978(); if (!sg.lg) fn_00adea8c("FIOS %s initialized\n", "1.3.2"); ini = true; } }
// as ._Z10f_00ac7b74PK11Pm_00ac7b74 00ac7b74
