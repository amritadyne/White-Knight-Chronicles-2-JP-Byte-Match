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

struct Nm_00ad90a8 { const char* s; u32 h; };
struct Op_00ad90a8 { u32 z[13]; const char* w52; u32 w56, w60; int ty; u32 w68; Nm_00ad90a8 nm; u32 z1[8]; u64 a112; u64 a120; s64 a128; u32 z2[18]; u32 st; };
extern double tk __asm__("lbl_015502a8"); extern const char* const nt[] __asm__("lbl_013549b8");
extern "C" { int fn_00bcdc20(char*, u32, const char*, ...); void fn_00adea8c(const char*, ...); }
static inline s64 tb() { s64 t; __asm__ volatile("1: mftb %0; cmpwi 7,%0,0; beq- 7,1b" : "=r"(t) : : "cr7"); return t; }
static inline bool isf(int t) { return t == 17 || t == 10 || t == 11; }
static inline const char* nmo(u32 t) { return t < 20 ? nt[t] : "UNKNOWN"; }
static inline u64 us(s64 t) { return (u64)((double)t / tk); }
static inline s64 ml(s64 u) { return (u + 999) / 1000; }
static inline float fl_(s64 m) { return (float)m / 1000.0f; }
static inline float sec() { return (float)ml(us(tb())) / 1000000.0f; }
static inline const char* ne(const char* s) { return *(const u8*)s ? s : ""; }
static inline const char* nn1(const char* const& p) { u32 s = (u32)p; const char* r = ""; if (*(const u8*)s != 0) r = (const char*)s; return r; }
static inline const char* nn2(const char* p) { u32 s = (u32)p; if (*(const u8*)s != 0) return p; return ""; }
static inline const char* nn3(const char* p) { return *(const u8*)(u32)p != 0 ? p : ""; }
static inline const char* nn4(const char* p) { return (p && *p) ? p : ""; }
static inline const char* nn5(u32 s) { u32 r = (u32)""; if (*(const u8*)s != 0) r = s; return (const char*)r; }
static inline const char* nn6(u32 s) { return *(const u8*)s != 0 ? (const char*)s : ""; }
static inline const char* nn7(u32 s) { u32 k = s; if (*(const u8*)s == 0) k = (u32)""; return (const char*)k; }
static inline int tyo(const Op_00ad90a8* o) { if (o->st >= 9 && o->st <= 11) return 17; return o->ty; }
void f_00ad90a8(Op_00ad90a8* o, const char* w) { int ty = (u32)(o->st - 9) <= 2 ? 17 : o->ty; char b[80]; if (isf(ty)) { if (o->a128 == 0x7fffffffffffffffLL) fn_00bcdc20(b, 80, "off=$%016llX, len=max,       ", o->a112); else fn_00bcdc20(b, 80, "off=$%016llX, len=$%08llX", o->a112, o->a128); } else if (ty == 5) fn_00bcdc20(b, 80, "off=$%016llX,                ", o->a112); else { b[0] = ' '; b[1] = 0; } fn_00adea8c("%09.4f: %14s op $%08X, %-10s %-39s%s\n", sec(), w, (int)o->w60, nmo(ty), b, nn1(o->w52)); }
// as ._Z10f_00ad90a8P11Op_00ad90a8PKc 00ad90a8
