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
struct Op { Op* nx; u32 z[6];  u32 fl; u32 z1[4];  volatile u32 st; u32 z2[3];  int a64;  int er; };
struct T { u32 z[14]; M m; u32 z1[110]; Op* l; };
extern "C" { static __attribute__((noinline)) void fn_00ad493c(T* a0, Op* a1, void* a2) { __asm__ volatile("" : : "r"(a0), "r"(a1), "r"(a2) : "memory"); stub_any(); } }
extern "C" void fn_00acaa14(Op*, int, int);
extern "C" { static __attribute__((noinline)) void fn_00ad536c(T* a0, Op* a1) { __asm__ volatile("" : : "r"(a0), "r"(a1) : "memory"); stub_any(); } }
extern "C" void fn_00adfe40(M*);
extern "C" void fn_00adfd88(M*);
static inline void ps(Op** h, Op* o) { o->nx = *h; *h = o; }
void f(T* t, Op* o) { while (o) { Op* n = o->nx; o->er = 0x80010708; o->nx = 0; ps(&t->l, o); fn_00ad493c(t, o, &o->a64); if (o->fl & 0x400) { fn_00adfd88(&t->m); u32 w = ld(&o->st) & 0x100; fn_00acaa14(o, 1, 0); if (w) fn_00adfe40(&t->m); fn_00ad536c(t, o); } o = n; } }