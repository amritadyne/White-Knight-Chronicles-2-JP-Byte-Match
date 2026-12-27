#include "wkc2.h"
extern "C" void stub_any();
struct R3_00b5c894 { u8 a; void* p; int q; };
struct Nn_00b5c894 { virtual void v0(); virtual void v1(); virtual void v2(); virtual bool more(int); virtual void a16(); virtual void next(); virtual int kind(); virtual void v7(); virtual void v8(); virtual void v9(); virtual int a40(); virtual void v11(); virtual void v12(); virtual void v13(); virtual void v14(); virtual void v15(); virtual void v16(); virtual void v17(); virtual void* a72(int); };
static inline void g(Nn_00b5c894* n, R3_00b5c894* r) { n->a16(); while (n->more(0)) { if (n->kind() == 7) { int q = (int)n->a40(); r->q = q; r->p = n->a72((int)q); } } n->next(); }
void f_00b5c894(void* t, Nn_00b5c894* n, R3_00b5c894* r) { r->p = 0; r->q = 0; g(n, r); }
// as ._Z10f_00b5c894PvP11Nn_00b5c894P11R3_00b5c894 00b5c894
