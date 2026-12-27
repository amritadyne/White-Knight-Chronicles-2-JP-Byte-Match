#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
struct V {  void* a; void* b; int c;  u64 d;  void* e; V& operator=(const V& o) { a = o.a; b = o.b; c = o.c; d = o.d; e = o.e; return *this; } };
struct GG { V v; }; extern GG G __asm__("lbl_0153d210");
struct Nm {  const char* s;  int h; };
extern "C" u32 fn_00aceee0(const char*);
struct S {  u32 ty;  volatile u32 er; Nm nm; V v; u64 q[2];  s64 w; u64 z;  const void* p; u16 f; };

struct T { u32 z[32]; }; struct Q { u32 z[9]; S* s; };
extern "C" { static __attribute__((noinline)) void fn_00acc2d0(T* a0, Q* a1, void* a2, void* a3, const char* a4) { __asm__ volatile("" : : "r"(a0), "r"(a1), "r"(a2), "r"(a3), "r"(a4) : "memory"); stub_any(); } }
static inline void sn(Nm* n, const char* s) { n->s = s; n->h = fn_00aceee0(s); }
static inline void si(S* s) { __builtin_memset(s, 0, sizeof(*s)); }
struct Q_tw : Q {};

static inline void sm_(Nm* n, const char* s) { u32 k = fn_00aceee0(s); n->s = s; n->h = k; }
struct Sw { Q* q; S* o; Sw(Q* a, S* n) : q(a), o(a->s) { a->s = n; } ~Sw() { q->s = o; } };
struct T_tw : T {};
int f(T* t, Q* q, void* a, void* b, const void* path, const void* p) {  Q_tw* r = (Q_tw*)q; S s = {0}; sn(&s.nm, 0); s.v = G.v; s.ty = 8; sn(&s.nm, (const char*)path); s.p = p; S* o = r->s; r->s = &s; fn_00acc2d0(t, q, a, b, (const char*)path); r->s = o; return s.er; }