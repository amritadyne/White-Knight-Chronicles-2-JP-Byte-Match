#include "wkc2.h"
extern "C" void stub_any();
struct R3 { u8 a; void* p; int q; };
struct Nn { virtual void v0(); virtual void v1(); virtual void v2(); virtual bool more(int); virtual void a16(); virtual void next(); virtual int kind(); virtual void v7(); virtual void v8(); virtual void v9(); virtual void* a40(); virtual void v11(); virtual void v12(); virtual void v13(); virtual void v14(); virtual void v15(); virtual void v16(); virtual void v17(); virtual void* a72(int); };
static inline void g(Nn* n, R3* r) { n->a16(); while (n->more(0)) { if (n->kind() == 7) { int q = (int)n->a40(); r->q = q; r->p = n->a72((int)q); } } n->next(); }
void f(void* t, Nn* n, R3* r) { r->p = 0; r->q = 0; g(n, r); }
// as ._Z1fPvP2NnP2R3 00b5c894
