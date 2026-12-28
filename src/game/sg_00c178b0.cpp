// Index-linked pool: puts every node on the free list between two end nodes.
#include "wkc2.h"
struct node { u16 next, prev, index; };
struct nodes { node* p; };
struct pool { nodes* n; void* data; u32 free; u32 max; };
extern "C" void fn_00c178b0(pool* p, nodes* ns, void* data, u32 n)
{
    if (n > 0xfffe)
        return;
    p->max = p->free = n; p->data = data; p->n = ns;
    if (n == 0 || ns == 0 || data == 0)
        return;
    node* a = ns->p; u32 tl = n + 1;
    node* h = &a[n];
    node* t = a + tl;
    h->index = 0xffff; h->prev = 0xffff; h->next = tl;
    t->next = 0xffff; t->prev = n; t->index = 0xffff;
    for (u32 i = 0; i < n; ++i) {
        node* x = &a[i];
        x->next = tl; x->prev = t->prev; x->index = i;
        a[t->prev].next = i;
        t->prev = i;
    }
}
