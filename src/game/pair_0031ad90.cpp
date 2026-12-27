#include "wkc2.h"
struct T { u32 z; char p[208]; u16 next; char q[0]; };
extern "C" int fn_00330ec0(T*);
struct P { T* base; };
struct L { u16 head; u16 a, b, c, d, e; P* pool; inline u32 at(u16 i) { if (i == 0) return 0; return (u32)pool->base + i * 216 - 216; } inline u32 first() { return at(head); } inline u32 nx(T* t) { return at(t->next); } inline u32 next(u32 e) { return at(((T*)e)->next); }  };
struct A { char p[16]; L l; };
extern "C" T* fn_0031ad90(A* a, int id, int n) { L& l = a->l; if (!id) return 0; u32 k = 0; for (u32 e = l.first(); e; e = l.next(e)) { if (id == fn_00330ec0((T*)e)) { if (k++ == n) return (T*)e; } } return 0; }
