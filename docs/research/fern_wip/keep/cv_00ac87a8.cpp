#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
struct V {  u32 a; int b; u32 c;  u64 d;  u32 e; V& operator=(const V& o) { a = o.a; b = o.b; c = o.c; d = o.d; e = o.e; return *this; } };
struct GG {  void* m; u32 z; V v;  void* l; }; extern GG G __asm__("lbl_0153d208");
struct Nm {  const char* s;  u32 h; };
extern "C" bool fn_00aceee0(const char*);
struct S {  u32 ty;  volatile int er; Nm nm; V v; u64 q[2];  s64 w; u64 z;  const void* p; u16 f; };

struct I { u32 z[9]; S* s; u64 y[3]; };
struct T { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual void v4(); virtual void v5(I*); virtual void v6(); u32 z[25];  void* q104; u32 z2[8];  u32 w140; };
extern "C" bool fn_00c5eb48(T*);
static inline void sn(Nm* n, const char* s) { n->s = s; n->h = fn_00aceee0(s); }
static inline void si(S* s) { __builtin_memset(s, 0, sizeof(*s)); }
static inline int go(T* t, S* s) { I i = {0}; i.s = s; t->v5(&i); return s->er; }
void f(T* t, void* path) { fn_00c5eb48(t); S s = {0}; sn(&s.nm, 0); s.ty = 1; s.w = t->w140 << 3; s.er = 0x80010701; s.v = G.v; s.p = path; go(t, &s); s.er;}