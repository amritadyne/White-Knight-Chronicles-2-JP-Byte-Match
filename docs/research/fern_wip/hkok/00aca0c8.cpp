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
struct M { u64 z[5]; }; struct C { u64 z[3]; };
struct Al { virtual void* v0(u32, u32, int, int); virtual void v1(void*, u32, int, int); };
struct SG { u32 z[2]; Al* al; }; extern SG sg __asm__("lbl_0141c5d8");
struct G { M* volatile m; C* volatile c; }; G g; extern const char n1[] __asm__("lbl_01207b08"); extern const char n2[] __asm__("lbl_01207b10");
extern "C" { void fn_00adf308(M*, const char*); void fn_00adfefc(M*); void fn_00adf134(C*, const char*, const char*, M*); void fn_00adf080(C*); }
static inline u32 cy(volatile u32* a, volatile u32* b, u32 n) { u32 r; do { r = __lwarx(a); if (r != 0) break; } while (!__stwcx(b, n)); return r; }
template <class T> static inline T* t1(T* volatile* p, T* n) { T* r; do { r = (T*)__lwarx((volatile u32*)p); if (r != 0) break; } while (!__stwcx((volatile u32*)p, (u32)n)); return r; }
template <class T> static inline T* t2(T* volatile* p, T* n) { do { T* r = (T*)__lwarx((volatile u32*)p); if (r != 0) return r; } while (!__stwcx((volatile u32*)p, (u32)n)); return 0; }
template <class T> static inline T* t3(T* volatile* p, T* o, T* n) { T* r; do { r = (T*)__lwarx((volatile u32*)p); if (r != o) break; } while (!__stwcx((volatile u32*)p, (u32)n)); return r; }
template <class T> static inline T* t4(T* volatile* p, T* o, T* n) { do { T* r = (T*)__lwarx((volatile u32*)p); if (r != o) return r; } while (!__stwcx((volatile u32*)p, (u32)n)); return o; }
template <class T> static inline T* t5(T* volatile* p, T* o, T* n) { return (T*)casr((volatile u32*)p, (u32)o, (u32)n); }
template <class T> static inline T* t6(T* volatile* p, T* o, T* n) { return (T*)casi((volatile u32*)p, (u32)o, (u32)n); }
template <class T> static inline bool t7(T* volatile* p, T* n) { return cas((volatile u32*)p, 0, (u32)n); }
template <class T> static inline T* t8(T* volatile* p, T* n) { volatile u32* q = (volatile u32*)p; volatile u32* s = (volatile u32*)p; T* r; do { r = (T*)__lwarx(q); if (r != 0) break; } while (!__stwcx(s, (u32)n)); return r; }
template <class T> static inline T* t9(T* volatile* p, T* n) { int r; do { r = (int)__lwarx((volatile u32*)p); if (r != 0) break; } while (!__stwcx((volatile u32*)p, (u32)n)); return (T*)r; }
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
struct MM : M { MM(const char* s) { fn_00adf308(this, s); } ~MM() { fn_00adfefc(this); } }; struct CC : C { CC(const char* s, const char* t, M* m) { fn_00adf134(this, s, t, m); } ~CC() { fn_00adf080(this); } };
static inline u32 cz(volatile u32* p, u32 n) { u32 r; do { r = __lwarx(p); if (r != 0) break; } while (!__stwcx(p, n)); return r; }
void f(M** pm, C** pc) { G* h = &g; M* m; while ((m = (M*)ld((volatile u32*)&h->m)) == 0) { void* q = sg.al->v0(40, 0x10330103, 0, 0); void* n = q ? new (q) MM(n1) : 0; int o = n != 0; if (unlikely(!o)) continue; if (likely(t7(&h->m, (M*)n))) continue; if (o) { fn_00adfefc((M*)n); sg.al->v1((void*)n, 0x10330103, 0, 0); } } C* c; while ((c = (C*)ld((volatile u32*)&h->c)) == 0) { void* q = sg.al->v0(24, 0x10340103, 0, 0); void* n = q ? new (q) CC(n1, n2, m) : 0; int o = n != 0; if (unlikely(!o)) continue; if (likely(t7(&h->c, (C*)n))) continue; if (o) { fn_00adf080((C*)n); sg.al->v1((void*)n, 0x10340103, 0, 0); } } if (pm) *pm = m; if (pc) *pc = c; }
// as ._Z1fPP1MPP1C 00aca0c8
