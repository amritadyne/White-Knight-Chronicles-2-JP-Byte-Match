#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
struct V { u32 a, b, c; u64 d; u32 e; V& operator=(const V& o) { a = o.a; b = o.b; c = o.c; d = o.d; e = o.e; return *this; } };
struct GG { u8 m; u32 z; V v; void* l; }; extern GG G __asm__("lbl_0153d208");
struct Nm { const char* s; u32 h; };
extern "C" u32 fn_00aceee0(const char*);
struct S { u32 ty; volatile int er; Nm nm; V v; u64 q; u64 w; u64 z[2]; const void* p; u16 f; };
static inline void init(S& s) { __builtin_memset(&s, 0, 86); }
struct I { u32 z[9]; S* s; u64 y[3]; };
struct T { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual void v4(); virtual void v5(I*); virtual void v6(); u32 z[25]; char q104; u32 z2[8]; bool w140; };
extern "C" bool fn_00c5eb48(T*);
void f(T* t, u32 path) { fn_00c5eb48(t); S s = {0} ; s.nm.s = 0; s.nm.h = fn_00aceee0(0); s.ty = 1; s.v = G.v; I i; __builtin_memset(&i, 0, 64); s.p = (void*)path; s.w = t->w140 << 3; i.s = &s; s.er = 0x80010701; t->v5(&i); s.er; s.er; }