extern "C" void stub_any();
#include "wkc2.h"
#include <ppu_intrinsics.h>
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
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

struct Al { virtual void* v0(u32, u32, int, int); virtual void v1(void*, u32, int, int); }; struct SG { u32 z[2]; Al* al; }; extern SG sg __asm__("lbl_0141c5d8");
struct M { u64 z[5]; }; struct RW; struct T; extern "C" { void fn_00ac8310(T*, const char*); void fn_00adf308(M*, const char*); void fn_00ae022c(RW*, const char*); void fn_00ae04ec(RW*); void fn_00ac7a50(char*, const char*, u32); int fn_00bcdd80(const char*, const char*, u32); void fn_00ac9630(T*, void*, void*, void*, void*); void fn_00ada0d8(); }
struct RW { u64 z[3]; RW() {} RW(const char* n) { fn_00ae022c(this, n); } ~RW() { fn_00ae04ec(this); } };
struct T { void* vt; u32 z[17]; s64 a72; u8 z1[72]; M m; int a192; s64 a200; u64 rw[3]; u8 z2[258]; u8 a490; u8 z3[255]; char a746[256]; bool a1002; };
extern u32 vtb[] __asm__("lbl_01366050");  extern u32 fd[] __asm__("lbl_013d7488");
static inline Al* ga() { return sg.al; } static inline void* na(u32 n) { return sg.al->v0(n, 0x10440102, 0, 0); } static inline void* nb(u32 n, u32 t) { Al* a = sg.al; return a->v0(n, t, 0, 0); } static inline RW* mk(const char* n) { void* q = sg.al->v0(24, 0x10440102, 0, 0); return q ? new (q) RW(n) : 0; }
static inline void dl(RW* n) { if (n) { n->~RW(); sg.al->v1(n, 0x10440102, 0, 0); } }
static inline bool cz(volatile u32* p, RW* n) { do { u32 r = __lwarx(p); if (r != 0) return false; } while (!__stwcx(p, (u32)n)); return true; }
static inline int ck(volatile u32* p, u32 o, u32 n) { u32 r; do { r = __lwarx(p); if (r != o) break; } while (!__stwcx(p, n)); return r; }
typedef RW* volatile VP;
static inline RW* q1(VP* p, RW* o, RW* n) { return (RW*)casr((volatile u32*)p, (u32)o, (u32)n); }
static inline RW* q2(VP* p, RW* o, RW* n) { return (RW*)casi((volatile u32*)p, (u32)o, (u32)n); }
static inline bool q3(VP* p, RW* o, RW* n) { return cas((volatile u32*)p, (u32)o, (u32)n); }
static inline bool q4(VP* p, RW* o, RW* n) { return q1(p, o, n) == o; }
static inline RW* q5(VP* p, RW* o, RW* n) { do { RW* r = (RW*)__lwarx((volatile u32*)p); if (r != o) return r; } while (!__stwcx((volatile u32*)p, (u32)n)); return o; }
static inline bool q6(VP* p, RW* o, RW* n) { RW* r; do { r = (RW*)__lwarx((volatile u32*)p); if (r != o) return false; } while (!__stwcx((volatile u32*)p, (u32)n)); return true; }
static inline bool q7(RW* n, VP* p) { return cas((volatile u32*)p, 0, (u32)n); }
static inline bool q8(VP* p, RW* n) { return cas((volatile u32*)p, 0, (u32)n); }
static inline RW* lq(VP* p) { RW* o = *p; __asm__ volatile("isync" : : : "memory"); return o; }
struct AL { VP p; RW* get() { return lq(&p); } bool set(RW* o, RW* n) { return q3(&p, o, n); } RW* xs(RW* o, RW* n) { return q5(&p, o, n); } };
static inline RW* rp(RW* volatile* p) { RW* v = *p; __isync(); return v; }
static u8 zz[0x13020]; static VP lkv; extern "C" u8* stub_gz() { return zz; }

void f(T* t, const char* path) { fn_00ac8310(t, path); t->vt = vtb; fn_00adf308(&t->m, "ps3media::m_dirLock"); t->a192 = -1; t->a200 = 0; fn_00ae022c((RW*)t->rw, "ps3media::m_fdLock"); t->a490 = 0; fn_00ac7a50(t->a746, path, 256); bool h = true; if (fn_00bcdd80(t->a746, "/dev_hdd0", 9) != 0) h = fn_00bcdd80(t->a746, "/dev_hdd1", 9) == 0; t->a1002 = h; t->a72 = 1; if (ld((volatile u32*)&lkv) == 0) { RW* n = mk("ps3media::g_fdIndirectionRWLock"); if (!(casr((volatile u32*)&lkv, 0, (u32)n) == 0)) dl(n); } fn_00ac9630(t, (void*)fd, 0, 0, 0); }
// as ._Z1fP1TPKc 00adabf8