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
struct M_00aca0c8 { u64 z[5]; }; struct C_00aca0c8 { u64 z[3]; };
struct Al_00aca0c8 { virtual void* v0(u32, u32, int, int); virtual void v1(void*, u32, int, int); };
struct SG_00aca0c8 { u32 z[2]; Al_00aca0c8* al; }; extern SG_00aca0c8 sg __asm__("lbl_0141c5d8");
struct G_00aca0c8 { M_00aca0c8* volatile m; C_00aca0c8* volatile c; }; G_00aca0c8 g; extern const char n1[] __asm__("lbl_01207b08"); extern const char n2[] __asm__("lbl_01207b10");
extern "C" { void fn_00adf308(M_00aca0c8*, const char*); void fn_00adfefc(M_00aca0c8*); void fn_00adf134(C_00aca0c8*, const char*, const char*, M_00aca0c8*); void fn_00adf080(C_00aca0c8*); }
static inline u32 cy(volatile u32* a, volatile u32* b, u32 n) { u32 r; do { r = __lwarx(a); if (r != 0) break; } while (!__stwcx(b, n)); return r; }
template <class T_00aca0c8> static inline T_00aca0c8* t1(T_00aca0c8* volatile* p, T_00aca0c8* n) { T_00aca0c8* r; do { r = (T_00aca0c8*)__lwarx((volatile u32*)p); if (r != 0) break; } while (!__stwcx((volatile u32*)p, (u32)n)); return r; }
template <class T_00aca0c8> static inline T_00aca0c8* t2(T_00aca0c8* volatile* p, T_00aca0c8* n) { do { T_00aca0c8* r = (T_00aca0c8*)__lwarx((volatile u32*)p); if (r != 0) return r; } while (!__stwcx((volatile u32*)p, (u32)n)); return 0; }
template <class T_00aca0c8> static inline T_00aca0c8* t3(T_00aca0c8* volatile* p, T_00aca0c8* o, T_00aca0c8* n) { T_00aca0c8* r; do { r = (T_00aca0c8*)__lwarx((volatile u32*)p); if (r != o) break; } while (!__stwcx((volatile u32*)p, (u32)n)); return r; }
template <class T_00aca0c8> static inline T_00aca0c8* t4(T_00aca0c8* volatile* p, T_00aca0c8* o, T_00aca0c8* n) { do { T_00aca0c8* r = (T_00aca0c8*)__lwarx((volatile u32*)p); if (r != o) return r; } while (!__stwcx((volatile u32*)p, (u32)n)); return o; }
template <class T_00aca0c8> static inline T_00aca0c8* t5(T_00aca0c8* volatile* p, T_00aca0c8* o, T_00aca0c8* n) { return (T_00aca0c8*)casr((volatile u32*)p, (u32)o, (u32)n); }
template <class T_00aca0c8> static inline T_00aca0c8* t6(T_00aca0c8* volatile* p, T_00aca0c8* o, T_00aca0c8* n) { return (T_00aca0c8*)casi((volatile u32*)p, (u32)o, (u32)n); }
template <class T_00aca0c8> static inline bool t7(T_00aca0c8* volatile* p, T_00aca0c8* n) { return cas((volatile u32*)p, 0, (u32)n); }
template <class T_00aca0c8> static inline T_00aca0c8* t8(T_00aca0c8* volatile* p, T_00aca0c8* n) { volatile u32* q = (volatile u32*)p; volatile u32* s = (volatile u32*)p; T_00aca0c8* r; do { r = (T_00aca0c8*)__lwarx(q); if (r != 0) break; } while (!__stwcx(s, (u32)n)); return r; }
template <class T_00aca0c8> static inline T_00aca0c8* t9(T_00aca0c8* volatile* p, T_00aca0c8* n) { int r; do { r = (int)__lwarx((volatile u32*)p); if (r != 0) break; } while (!__stwcx((volatile u32*)p, (u32)n)); return (T_00aca0c8*)r; }
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
struct MM_00aca0c8 : M_00aca0c8 { MM_00aca0c8(const char* s) { fn_00adf308(this, s); } ~MM_00aca0c8() { fn_00adfefc(this); } }; struct CC_00aca0c8 : C_00aca0c8 { CC_00aca0c8(const char* s, const char* t, M_00aca0c8* m) { fn_00adf134(this, s, t, m); } ~CC_00aca0c8() { fn_00adf080(this); } };
static inline u32 cz(volatile u32* p, u32 n) { u32 r; do { r = __lwarx(p); if (r != 0) break; } while (!__stwcx(p, n)); return r; }
void f_00aca0c8(M_00aca0c8** pm, C_00aca0c8** pc) { G_00aca0c8* h = &g; M_00aca0c8* m; while ((m = (M_00aca0c8*)ld((volatile u32*)&h->m)) == 0) { void* q = sg.al->v0(40, 0x10330103, 0, 0); void* n = q ? new (q) MM_00aca0c8(n1) : 0; int o = n != 0; if (unlikely(!o)) continue; if (likely(t7(&h->m, (M_00aca0c8*)n))) continue; if (o) { fn_00adfefc((M_00aca0c8*)n); sg.al->v1((void*)n, 0x10330103, 0, 0); } } C_00aca0c8* c; while ((c = (C_00aca0c8*)ld((volatile u32*)&h->c)) == 0) { void* q = sg.al->v0(24, 0x10340103, 0, 0); void* n = q ? new (q) CC_00aca0c8(n1, n2, m) : 0; int o = n != 0; if (unlikely(!o)) continue; if (likely(t7(&h->c, (C_00aca0c8*)n))) continue; if (o) { fn_00adf080((C_00aca0c8*)n); sg.al->v1((void*)n, 0x10340103, 0, 0); } } if (pm) *pm = m; if (pc) *pc = c; }
// as ._Z10f_00aca0c8PP10M_00aca0c8PP10C_00aca0c8 00aca0c8
