// Table of slots linked by 1-based 16-bit indices (used list, free list).
#include "wkc2.h"
struct Ob { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual void v4(); virtual void v5(); virtual void v6(); virtual void v7(); virtual void v8(); virtual void v9(); virtual void v10(); virtual void v11(); virtual void v12(); virtual void v13(); virtual void run(u32, u32); };
struct En { Ob* v; u32 k; u16 nx; u16 pv; };
struct Bl { En* d; };
struct Ta { u16 hd, tl, n; u16 z[3]; Bl* b; En* at(u16 i) const { return i ? &b->d[i - 1] : 0; } En* first() const { return at(hd); } En* next(En* e) const { return at(e->nx); } };
struct T { char c[36]; Ta t; void go(u32 x, u32 y) { for (En* e = t.at(t.hd); e; e = t.at(e->nx)) e->v->run(x, y); } };
extern "C" void fn_00c2badc(T* p, u32 x, u32 y) { Ta& t = p->t; for (En* e = t.at(t.hd); e; e = t.at(e->nx)) e->v->run(x, y); }
