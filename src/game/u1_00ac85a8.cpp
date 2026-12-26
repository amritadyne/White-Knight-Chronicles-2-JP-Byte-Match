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
struct Bf_00ac85a8 { char a[256]; };
static inline bool s1(char c) { return c == '/' || c == '\\'; }
static inline bool se(char c) { return (c == '/') | (c == '\\') | (c == 0); }
static inline bool al(char c) { return (u8)((c & ~0x20) - 'A') <= 25; }
static inline bool rt(char* d, char*& p) { if (p == d) return false; while (--p > d && *p != '/') ; return true; }
int f_00ac85a8(const u8* s, void* d) { const char* q = (const char*)s; char* p = (char*)d; char* e = p + 256;
if (s[1] == ':') { if (al(*s)) return false; }
char c = '/'; do { if (c == '\\' || c == '/') { if (likely(!se(*q))) { if (likely(*q != '.')) *p++ = '/'; else if (se(q[1])) q++; else { const u8* n = (const u8*)q + 2; if (q[1] == '.' && se(*n)) { q = (const char*)n; if ((u32)d == (u32)p) return false; while ((void*)--p > d && *p != '/') ; } else *p++ = '/'; } } } else { *p++ = c; } nx: if (unlikely(p >= e)) return false; } while ((c = *q++) != 0);
if (unlikely(d == (void*)p)) *p++ = '/'; *p = 0; return true;
}
// as ._Z10f_00ac85a8PKhPv 00ac85a8
