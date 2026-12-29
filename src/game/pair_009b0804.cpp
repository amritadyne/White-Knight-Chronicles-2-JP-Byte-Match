#include "wkc2.h"
extern "C" void* fn_00bc80a0(void*, int, u32);
template<class T, int N> struct Pool { struct E { T d; int idx, prev, next; void sn(E* b) { next = b ? b->idx : -1; } void sp(E* a) { prev = a ? a->idx : -1; } }; E e[N]; int head, tail; int count;
E* at(int i) { return i >= 0 && count ? &e[i] : 0; } E* first() { return at(head); } E* nx(E* p) { return p->next < 0 ? 0 : &e[p->next]; } E* pv(E* p) { return p->prev < 0 ? 0 : &e[p->prev]; }
void clear() { fn_00bc80a0(this, -1, sizeof(*this)); count = 0; }
void rem(E* p) { if (count) { E* a = pv(p); E* b = nx(p); if (a) { if (b) a->next = b->idx; else a->next = -1; } else if (b) head = b->idx; else head = -1; if (b) b->prev = a ? a->idx : -1; else if (a) tail = a->idx; else tail = -1; p->idx = -1; p->prev = -1; p->next = -1; if (--count == 0) clear(); } } };
struct D { u32 k0[6]; int k24; u32 z[2]; }; struct S { char p[972]; Pool<D, 16> k; }; struct A { char p[24]; int k24; };
extern "C" void fn_009b0804(S* s, A* a) { Pool<D, 16>* q = &s->k; for (Pool<D, 16>::E* e = q->first(); e; e = q->nx(e)) if (e->d.k24 == a->k24) { q->rem(e); return; } }
