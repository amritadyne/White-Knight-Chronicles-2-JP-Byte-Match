#include "wkc2_ref.h"

inline void* operator new(__SIZE_TYPE__, void* p) { return p; }
void operator delete(void* p, void* q) __asm__("fn_00bc39d0");
struct V_002d7f30 { virtual void a(); virtual void b(); virtual void* c(); };
struct GG_002d7f30 { V_002d7f30* v; int a, b, n; };
extern GG_002d7f30 g_gg;
struct Q_002d7f30 { Q_002d7f30(u8, void*) __asm__("fn_002d73f8"); int x; };
extern "C" void fn_002d7048(void*);
extern "C" Q_002d7f30* fn_002d7f30(u8 a, void* b) { Q_002d7f30* q = new (g_gg.v->c()) Q_002d7f30(a, b); fn_002d7048(q); g_gg.n++; return q; }
// as .fn_002d7f30 002d7f30
