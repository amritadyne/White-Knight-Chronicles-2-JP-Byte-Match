#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
static inline u32 ld(volatile u32* p) { u32 v = *p; __isync(); return v; }
static inline bool cas(volatile u32* p, u32 o, u32 n) { u32 r; do { r = __lwarx(p); if (r != o) break; } while (!__stwcx(p, n)); return r == o; }
static inline u32 casr(volatile u32* p, u32 o, u32 n) { u32 r; do { r = __lwarx(p); if (r != o) break; } while (!__stwcx(p, n)); return r; }
static inline int casi(volatile u32* p, u32 o, u32 n) { do { u32 r = __lwarx(p); if (r != o) return (int)r; } while (!__stwcx(p, n)); return (int)o; }
static inline void add(volatile u32* p, int d) { u32 o; do { o = ld(p); } while (unlikely(!cas(p, o, o + d))); }
static inline void orf(volatile u32* p, u32 f) { u32 o; do { o = ld(p); } while (unlikely(!cas(p, o, o | f))); }
static inline bool casb(volatile u32* p, u32 o, u32 n) { do { if (__lwarx(p) != o) return false; } while (!__stwcx(p, n)); return true; }
struct Av {  volatile u32 v; u32 get() const { u32 r = v; __isync(); return r; } };
struct M { u64 z[5]; };
struct Al { virtual void v0(); virtual void v1(void*, u32, int, int); }; struct SG { u32 z[2]; Al* al; }; extern SG sg __asm__("lbl_0141c5d8"); extern u32 VT[] __asm__("lbl_01365ff0");
typedef struct { char a[4]; } W4;
#define L1(b) ({ unsigned v_; __asm__ volatile("lwarx %0,%y1" : "=r"(v_) : "Z"(*(b))); v_; })
#define S1(b, v) ({ unsigned r_; __asm__ volatile("stwcx. %2,%y1\n\tmfocrf %0,0x80" : "=r"(r_), "=Z"(*(b)) : "r"(v) : "cr0"); r_ & 0x20000000; })
#define L2(b) ({ unsigned v_; __asm__ volatile("lwarx %0,0,%1" : "=r"(v_) : "r"(b)); v_; })
#define S2(b, v) ({ unsigned r_; __asm__ volatile("stwcx. %2,0,%1\n\tmfocrf %0,0x80" : "=r"(r_) : "r"(b), "r"(v) : "cr0", "memory"); r_ & 0x20000000; })
static inline bool ca(volatile u32* p, u32 o, u32 n) { u32 r; do { r = L1(p); if (r != o) break; } while (!S1(p, n)); return r == o; }
static inline bool cb(volatile u32* p, u32 o, u32 n) { u32 r; do { r = L2(p); if (r != o) break; } while (!S2(p, n)); return r == o; }
static inline bool cc(u32* p, u32 o, u32 n) { u32 r; do { r = __lwarx(p); if (r != o) break; } while (!__stwcx(p, n)); return r == o; }
static inline bool cd(W4* p, u32 o, u32 n) { u32 r; do { r = L1(p); if (r != o) break; } while (!S1(p, n)); return r == o; }
static inline bool ce(u64 p, u32 o, u32 n) { u32 r; do { r = __lwarx((void*)p); if (r != o) break; } while (!__stwcx((void*)p, n)); return r == o; }
static inline bool cf(u64 p, u32 o, u32 n) { u32 r; do { r = L2(p); if (r != o) break; } while (!S2(p, n)); return r == o; }
#define cC(p, o, n) cc((u32*)(p), o, n)
#define cD(p, o, n) cd((W4*)(p), o, n)
#define cE(p, o, n) ce((u64)(u32)(p), o, n)
#define cF(p, o, n) cf((u64)(u32)(p), o, n)
struct GG {  volatile u32 m; volatile u32 r; }; extern GG G2 __asm__("lbl_0153d238");
extern "C" void fn_00adf080(void*);
extern "C" void fn_00adfefc(void*);
static inline u64 g() { u32 p; while ((p = ld(&G2.r)) != 0) { while (!cb(&G2.r, p, 0)) p = ld(&G2.r); fn_00adf080((void*)p); sg.al->v1((void*)p, 0x10340103, 0, 0); } while ((p = ld(&G2.m)) != 0) { while (!cb(&G2.m, p, 0)) p = ld(&G2.m); fn_00adfefc((void*)p); sg.al->v1((void*)p, 0x10330103, 0, 0); } }
u32 f() { return g(); }