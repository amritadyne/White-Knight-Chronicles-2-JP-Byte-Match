// Index-linked pool: takes the first free item.
#include "wkc2.h"
struct node { u16 next, prev, index; };
struct nodes { node* p; };
struct item { char b[328]; };
struct items { item* p; };
struct pool { nodes* n; items* data; u32 max; u32 free; };
extern "C" item* fn_00c17b2c(pool* p)
{
    item* r = 0;
    if (p->n == 0) return r; if (p->data == 0) return r; if (p->max == 0) return r; if (p->free == 0) return r; nodes* n = p->n; items* d = p->data; u32 hd = p->max + 1;
    p->free--;
    node* a = n->p;
    node* h = &a[hd];
    node* x = &a[h->prev];
    a[x->prev].next = hd;
    h->prev = x->prev;
    r = &d->p[x->index];
    return r;
}
