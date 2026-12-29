#include "wkc2.h"
extern "C" void* fn_00bc2f30(void*, int, u32);
template<class T, int N> struct Pool { struct E { T d; int idx, prev, next; void sp(E* a) { prev = a ? a->idx : -1; } }; E e[N]; int head, tail; int count;
E* at(int i) { return i >= 0 && count ? &e[i] : 0; } E* first() { return at(head); } E* nx(E* p) { return p->next < 0 ? 0 : &e[p->next]; } E* pv(E* p) { return p->prev < 0 ? 0 : &e[p->prev]; }
E* add(const T& d) { for (u32 i = 0; i < N; i++) { E* p = &e[i]; if (p->idx < 0) { p->idx = i; E* q = at(tail); if (q) { q->next = i; p->prev = q->idx; } p->d = d; tail = p->idx; if (count == 0) { head = p->idx; tail = p->idx; } count++; return p; } } return 0; }
void clear() { fn_00bc2f30(this, -1, sizeof(*this)); count = 0; }
void rem(E* p) { if (count) { E* a = pv(p); E* b = nx(p); if (a) { if (b) a->next = b->idx; else a->next = -1; } else if (b) head = b->idx; else head = -1; if (b) b->sp(a); else if (a) tail = a->idx; else tail = -1; p->idx = -1; p->prev = -1; p->next = -1; if (--count == 0) clear(); } } };
struct D { u32 k0; u32 p[8]; }; typedef Pool<D, 64> S;
struct W { S k; }; extern "C" void fn_005bf1b8(W* q, u32 id) { for (S::E* e = q->k.first(); e; e = q->k.nx(e)) if (e->d.k0 == id) { __builtin_memset(&e->d, 0, sizeof(D)); q->k.rem(e); return; } }
