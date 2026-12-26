#include "wkc2.h"
extern "C" void stub_any();
struct R3 { u8 a; void* p; void* q; };
struct Nn { virtual void v0(); virtual void v1(); virtual void v2(); virtual bool more(int); virtual void a16(); virtual void next(); virtual int kind(); virtual void v7(); virtual void v8(); virtual void v9(); virtual void* a40(); virtual void v11(); virtual void v12(); virtual void v13(); virtual const char* a56(); virtual void v15(); virtual void v16(); virtual void v17(); virtual void* a72(); };
struct Tt { u32 a; void* b; void* c; };
struct Qq { u32 z[4]; u32 n16, n20; Tt* a24; Tt* a28; u32 z2[2]; u32 base; u32 cap, pos; inline void add(const char* s, void* p, void* q); inline void add(const char* s, const R3& r); inline void* al(s8 k) { u32 p = pos; if (cap <= p + k) return 0; pos = p + k; return (void*)(base + p); } };
inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
extern "C" { void fn_00b5c894(Qq*, Nn*, R3*); u32 fn_00b63da8(const char*); }
inline void Qq::add(const char* s, void* p, void* q) { Tt* t = (Tt*)al(12); t->a = fn_00b63da8(s); t->b = p; t->c = q; }
inline void Qq::add(const char* s, const R3& r) { Tt* t = (Tt*)al(12); t->a = fn_00b63da8(s); t->b = r.p; t->c = r.q; }
static inline void g(Qq* o, Nn* n) { n->a16(); while (n->more(0)) { if (n->kind() == 5) { const char* s = n->a56(); R3 r; fn_00b5c894(o, n, &r); R3 w = r; Tt* t = (Tt*)o->al(12); t->a = fn_00b63da8(s); t->c = w.q; t->b = w.p; o->n16++; } } n->next(); }
void f(Qq* o, Nn* n) { o->n16 = 0; o->a24 = (Tt*)o->al(0); g(o, n); if (0 == o->n16) o->a24 = 0; }
// as ._Z1fP2QqP2Nn 00b5eb54
