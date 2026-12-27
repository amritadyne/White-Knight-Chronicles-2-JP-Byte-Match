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

struct E_00ae2b18_00ae2b18 { u32 a, b, c, d; u32 e; u32 f; u16 g, i, j, k; } ; struct Qh_00ae2b18_00ae2b18; static inline bool lt(u32 a, u32 b) { if (a < b) return true; return false; } static inline bool lt2(u32 a, u16 b, u16 c) { return a < (u32)(b + c); } extern "C" { int fn_0105b048(void*); int fn_01059368(Qh_00ae2b18_00ae2b18*, const void*, u32) __asm__("fn_01059368"); int fn_00bcdc80(const char*); bool fn_00bcddd0(const char*, int); int fn_00bcc1d0(const char*, ...); }

bool f_00ae2b18(Qh_00ae2b18_00ae2b18* q, const void* in, u32 sz, void* out, u16 sb, u32 ex, u16 se, u32* cn, u32 ef, u16 bits, u32 op) { u32 tot = (sb + ex) + se;
if (unlikely(fn_0105b048((void*)in) != 0)) { fn_00bcdc80("EDGE ZLIB ERROR: Input compressed data is on stack (which is illegal)"); if (fn_0105b048((void*)in) != 0) fn_00bcddd0("edgezlib_inflate_queue.cpp:504 (!sys_process_is_stack((void*)pInputCompressedData))", 0); }
if (unlikely(fn_0105b048(out) != 0)) { fn_00bcdc80("EDGE ZLIB ERROR: Output uncompressed data is on stack (which is illegal)"); if (fn_0105b048(out) != 0) fn_00bcddd0("edgezlib_inflate_queue.cpp:507 (!sys_process_is_stack(pOutputUncompPartialBuff))", 0); }
if (__builtin_expect((u32)(sb + se) > tot, 0)) { fn_00bcc1d0("EDGE ZLIB ERROR: outputUncompSkipBeginSize(%d) + outputUncompSkipEndSize(%d) > expectedUncompressedSize(%d)\n", sb, se, tot); if ((u32)(sb + se) > tot) fn_00bcddd0("edgezlib_inflate_queue.cpp:512 (outputUncompSkipBeginSize + outputUncompSkipEndSize <= expectedUncompressedSize)", 0); }
if (cn != 0 && !(*cn > 0)) fn_00bcddd0("edgezlib_inflate_queue.cpp:514 ((pWorkToDoCounter == 0) || ((*pWorkToDoCounter) > 0))", 0);
if (tot < sz) fn_00bcc1d0("Warning: Compressed data at address 0x%08X is *bigger* than master data (%d > %d).  Pointless?\n", (u32)in, sz, tot);
if (((u32)cn & 3) != 0) fn_00bcddd0("edgezlib_inflate_queue.cpp:527 ((((uint32_t)pWorkToDoCounter) & 0x3) == 0)", 0);
E_00ae2b18_00ae2b18 e; e.a = (u32)in; e.b = (u32)out; e.c = sz; e.i = sb; e.d = ex; e.j = se; e.e = (u32)cn | op; e.f = ef; e.g = bits; e.k = 0; __lwsync(); int ret = fn_01059368(q, &e, 0); if (ret == (int)0x80410901) return false; if (ret != 0) fn_00bcddd0("edgezlib_inflate_queue.cpp:551 (0 == ret)", 0); return true; }
// as ._Z10f_00ae2b18P20Qh_00ae2b18_00ae2b18PKvjPvtjtPjjtj 00ae2b18
