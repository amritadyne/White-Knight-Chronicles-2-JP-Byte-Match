#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
struct V {  int a;  void* b;  int c;  u64 d;  u32 e; void set(const V* p) { a = p->a; b = p->b; c = p->c; d = p->d; e = p->e; } V& operator=(const V& o) { a = o.a; b = o.b; c = o.c; d = o.d; e = o.e; return *this; } };
struct GG { u8 m; s8 z; V v; s8 l; }; extern GG G __asm__("lbl_0153d208");
struct Nm {  const char* s;  u32 h; };
extern "C" u32 fn_00aceee0(const char*);
struct S {  u32 ty;  volatile int er; Nm nm; V v; u64 q[2];  u64 w; u64 z;  const void* p; u16 f; };

struct I { u32 z[9]; S* s; u64 y[3]; };
struct T { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual void v4(); virtual void v5(I*); virtual void v6(); u32 z[25]; u8 q104; u32 z2[8]; s8 w140; };
extern "C" bool fn_00c5eb48(T*);
static inline Nm& sn(Nm* n, const char* s) { n->h = fn_00aceee0(n->s); n->s = s; return *n; }
static inline void go(T* t, S* s) { I i = {0}; i.s = s; s->er = 0x80010701; t->v5(&i); }
static inline void go2(T* t, S* s) { s->er = 0x80010701; I i = {0}; i.s = s; t->v5(&i); }
static inline void go3(T* t, S* s) { I i = {0}; s->er = 0x80010701; i.s = s; t->v5(&i); }
static inline int go4(T* t, S* s) { I i = {0}; i.s = s; s->er = 0x80010701; t->v5(&i); return s->er; }
static inline int go5(T* t, S* s) { I i = {0}; s->er = 0x80010701; i.s = s; t->v5(&i); return s->er; }
void f(T* t) { fn_00c5eb48(t); S s = {0}; s.nm.s = 0; s.nm.h = fn_00aceee0(0); s.v = G.v; s.ty = 2; go(t, &s); s.er; s.er; }