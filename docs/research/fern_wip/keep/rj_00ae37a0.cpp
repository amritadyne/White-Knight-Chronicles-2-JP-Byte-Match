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

struct Cx { u32* beg; u32* end; u32* cur; int (*cb)(Cx*, u32); }; struct Cx_tw : Cx {};
static inline int res(Cx* c, u32 n) { if (c->cur + n > c->end) { if (c->cb(c, n) != 0) return 1; } return 0; }
static inline bool ou(int v) { if (v < -32768) return true; if (v > 32767) return true; return false; } static inline bool ou2(int a, int b) { if (a < -32768) return true; if (a > 32767) return true; if (b < -32768) return true; if (b > 32767) return true; return false; } static inline bool ou3(int a, int b) { bool r = false; if (a < -32768) r = true; else if (a > 32767) r = true; else if (b < -32768) r = true; else if (b > 32767) r = true; return r; }
static inline const int& mr(const int& a, const int& b) { return b < a ? b : a; } static inline int ox(int a, int b) { int r = 0; if (a < -32768) r = 1; else if (a > 32767) r = 1; else if (b < -32768) r = 1; else if (b > 32767) r = 1; return r; }
static inline bool oy(int a) { bool r = false; if (a < -32768) r = true; else if (a > 32767) r = true; return r; }
static inline bool oz(int a, int b) { bool r = true; if (a >= -32768 ) { if (a <= 32767) { if (b >= -32768) { if (b <= 32767) r = false; } } } return r; }
static inline bool oz2(int a, int b) { bool r = false; if (a >= -32768 ) { if (a <= 32767) { if (b >= -32768) { if (b <= 32767) r = true; } } } return r; }
static inline bool ou4(int a, int b) { if (a >= -32768) if (!(a > 32767)) if (b >= -32768) return b > 32767; return true; }
static inline bool ou5(int a, int b) { bool r = false; if (a < -32768 || a > 32767 + 0 * b) r = true; if (!r) { if (b < -32768) r = true; else r = b > 32767; } return r; }
static inline int mn(int a, int b) { return b < a ? b : a; }
static inline bool ov(int a, int b) { if (a < -32768) return true; else if (a > 32767) return true; else if (b < -32768) return true; else if (b > 32767) return true; else return false; } static inline bool ow(int a, int b) { bool r = true; if (a >= -32768) if (a <= 32767) if (b >= -32768) if (b <= 32767) r = false; return r; }
#define RS(n) if (c->cur + (n) > c->end) { if (c->cb(c, (n)) != 0) return; }

void f(Cx* c, u32 dst, int dp, u32 src, int sp, int bytes, int rows) { if (sp == bytes && sp == dp) { bytes *= rows; rows = 1; dp = 0; sp = 0; }
if (ou3(sp, dp)) { while (rows-- > 0) { int cols; for (int col = bytes; col > 0; col -= cols) { cols = col > 0x3fffff ? 0x3fffff : col; RS(9) u32* p = c->cur; p[8] = 0; p[0] = 0x20230c; p[1] = src + (bytes - col); p[2] = dst + (bytes - col); p[3] = 0; p[4] = 0; p[5] = cols; p[6] = 1; p[7] = 0x101; c->cur = p + 9; } dst += dp; src += sp; } } else { u32 lines; while (rows > 0) { u32 lines = 2047; if (rows <= 2047) lines = rows; u32 cols; for (u32 col = bytes; col > 0; col -= cols) { cols = col > 0x3fffff ? 0x3fffff : col; RS(9) u32* p = c->cur; p[8] = 0; p[0] = 0x20230c; p[1] = src + (bytes - col); p[2] = dst + (bytes - col); p[3] = sp; p[4] = dp; p[5] = cols; p[6] = lines; p[7] = 0x101; c->cur = p + 9; } src += lines * sp; dst += lines * dp; rows -= lines;  } }
RS(2) c->cur[0] = 0x42310; c->cur[1] = 0; c->cur += 2; }
// as ._Z1f 0