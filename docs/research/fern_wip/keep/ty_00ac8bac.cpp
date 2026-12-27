#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
static inline u32 ld(volatile u32* p) { u32 v = *p; __isync(); return v; }
static inline bool cas(volatile u32* p, u32 o, u32 n) { u32 r; do { r = __lwarx(p); if (r != o) break; } while (!__stwcx(p, n)); return r == o; }
static inline u32 casr(volatile u32* p, u32 o, u32 n) { u32 r; do { r = __lwarx(p); if (r != o) break; } while (!__stwcx(p, n)); return r; }
static inline int casi(volatile u32* p, u32 o, u32 n) { do { u32 r = __lwarx(p); if (r != o) return (int)r; } while (!__stwcx(p, n)); return (int)o; }
static inline void add(volatile u32* p, int d) { u32 o; do { o = ld(p); } while (unlikely(!cas(p, o, o + d))); }
static inline void orf(volatile u32* p, u32 f) { u32 o; do { o = ld(p); } while (unlikely(!cas(p, o, o | f))); }
static inline bool casb(volatile u32* p, u32 o, u32 n) { do { if (__lwarx(p) != o) return false; } while (!__stwcx(p, n)); return true; }
struct Av {  volatile int v; u32 get() const { u32 r = v; __isync(); return r; } };
struct M { u64 z[5]; };
struct T {  int vt; u32 b4[3]; M m; T* nx; u32 z2[5];  int n; u32 z3; void** a; };
struct GG {  volatile u32 m; u32 z[9]; T* l; }; extern GG G __asm__("lbl_0153d208");
extern "C" { static __attribute__((noinline)) void fn_00ac8030() { stub_any(); } }
extern "C" { static __attribute__((noinline)) void fn_00ac7fc0(T* a0, u32* a1, const char*** a2) { __asm__ volatile("" : : "r"(a0), "r"(a1), "r"(a2) : "memory"); stub_any(); } }
extern "C" int fn_00ac7e60(const char*, const char*);
extern "C" void fn_00adfe40(M*);
extern "C" void fn_00adfd88(M*);
T* f(const char* s) { T* r = 0; if (s) { fn_00ac8030(); M* m = (M*)ld(&G.m); fn_00adfe40(m); for (r = G.l; r; r = r->nx) { u32 n = 0; const char** v = 0; fn_00ac7fc0(r, &n, &v); u32 i; for (i = 0; i < n; i++) if (v[i] && fn_00ac7e60(v[i], s) == 0) goto k; } k: fn_00adfd88(m); } return r; }