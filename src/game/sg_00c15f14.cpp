// Constructor of an index-linked pool with its items and nodes inside it.
#include "wkc2.h"
struct node { u16 next, prev, index; };
struct item { u8 b[2052]; };
struct nref { node* p; nref() {} nref(node* q) : p(q) {} };
struct iref { item* p; iref() {} iref(item* q) : p(q) {} };
struct pool {
    nref* n; iref* d; u32 max, free;
    pool() __asm__("fn_00c15e20");
    void init(nref* n, iref* d, u32 c) __asm__("fn_00c15e38");
};
static inline void zero(void* p, u32 n) { u8* q = (u8*)p; for (u32 i = 0; i < n; ++i) q[i] = 0; }
template <class T, int N> struct store {
    u8 b[N * sizeof(T)];
    T* p() { return (T*)b; }
    store() { zero(b, sizeof(b)); }
} __attribute__((aligned(16)));
struct pool_00c15f14 : pool {
    store<item, 48> items;
    store<node, 50> nodes;
    iref dr;
    nref nr;
    pool_00c15f14();
};
pool_00c15f14::pool_00c15f14()
{
    nr.p = nodes.p(); dr.p = items.p();
    init(&nr, &dr, 48);
}
