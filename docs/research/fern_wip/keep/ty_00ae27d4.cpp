#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
struct V {  int a; void* b; void* c;  u64 d;  int e; V& operator=(const V& o) { a = o.a; b = o.b; c = o.c; d = o.d; e = o.e; return *this; } }; extern const V G __asm__("lbl_0153d210");
struct Nm {  void* s;  void* h; };
struct T; struct T {  void* vt; int mg; Nm nm; V v; Nm p;  s64 a; u64 b; s64 c;  int d; int e; };
extern "C" void fn_00ab6c68(T*);
extern "C" bool fn_00c5f30c(T*);
void f(T* t, void* q) { fn_00ab6c68(t); t->v = G; t->nm.s = 0; t->nm.h = 0; Nm* n = &t->p; n->s = 0; n->h = 0; t->a = 0; t->b = 0; t->c = 0; t->d = 0; t->e = 0; fn_00c5f30c(t); t->mg = 0x66682020; t->p.s = q; }