#include "wkc2.h"
extern "C" void* fn_00bc2f30(void*, int, u32);
template<class T, int N> struct Pool { struct E { T d; int idx, prev, next; }; E e[N]; int head, tail; int count;
E* g(u32 i) { E* a = e; return a + i; } E* pv(E* p) { return p->prev < 0 ? 0 : g(p->prev); }
E* at(int i) { return i >= 0 && count ? g(i) : 0; } E* first() { return at(head); } E* nx(E* p) { return p->next < 0 ? 0 : g(p->next); }
E* al(int& o) { for (u32 i = 0; i < N; i++) { E* p = g(i); if (p->idx < 0) { p->idx = i; o = i; return p; } } return 0; }
void inc(E* p) { if (count == 0) { head = p->idx; tail = p->idx; } count++; }
E* add(const T& d) { int i; E* p = al(i); if (!p) return 0; E* q = at(tail); if (q) { q->next = i; p->prev = q->idx; } p->d = d; tail = p->idx; inc(p); return p; }
E* ins(E* q, const T& d) { int i; E* p = al(i); if (!p) return 0; p->d = d; E* r = pv(q); p->prev = q->prev; p->next = q->idx; q->prev = i; if (r) r->next = i; if (head == q->idx) head = p->idx; inc(p); return p; } };
struct M { char p[1060]; void* (*k1060)(u32); }; struct S { M* k0; char p[12]; Pool<void*, 40> k16; u16 k668[40]; };
extern "C" void fn_00c2e458(void*);
extern "C" void* fn_0055f2a8(S* s, u16 a) { void* v = s->k0->k1060(328); fn_00c2e458(v); s->k668[s->k16.add(v)->idx] = a; return v; }
