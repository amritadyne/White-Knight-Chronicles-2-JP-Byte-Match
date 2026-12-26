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
struct M_00ac9e08 { u64 z[5]; }; struct N_00ac9e08 { N_00ac9e08* nx; int n, mx, er; };
struct L_00ac9e08 { u8 z[96]; M_00ac9e08 m; };
struct Q_00ac9e08; typedef int (*Cb)(void*, Q_00ac9e08*, u8, void*);
struct Q_00ac9e08 { u32 z[5]; Cb cb; void* cx; u32 z1[10]; int e68; u32 z2[20]; volatile u32 st; L_00ac9e08* l; u32 z3[13]; int e212; N_00ac9e08* hd; };
static inline void rm(N_00ac9e08** h, N_00ac9e08* w) { N_00ac9e08** p = h; while (*p != w && *p != 0) p = &(*p)->nx; if (*p == 0) return; *p = w->nx; w->nx = 0; }
static inline void ad(N_00ac9e08** h, N_00ac9e08* w) { if (likely(w != 0)) { w->nx = *h; *h = w; } }
static inline int er(Q_00ac9e08* q) { if (q->e212) return q->e212; return q->e68; }
void f_00ac9e08(Q_00ac9e08** qs, int n, N_00ac9e08* w, bool on) { for (int i = 0; i != n; i++) { Q_00ac9e08* q = qs[i]; if (likely(q != 0)) { if (on) { if (ld(&q->st) != 0) { w->n++; int e = er(q); if (e) w->er = e; } else ad(&q->hd, w); } else { if (likely(w != 0)) rm(&q->hd, w); } } } }
// as ._Z10f_00ac9e08PP10Q_00ac9e08iP10N_00ac9e08b 00ac9e08
