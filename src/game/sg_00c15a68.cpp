// Index-linked pool: puts one item back on the free list.
#include "wkc2.h"
struct node { u16 next, prev, index; };
struct nodes { node* p; };
struct item { char b[2052]; };
struct items { item* p; };
struct pool { nodes* n; items* data; u32 max; u32 free; };
extern "C" void fn_00c15a68(pool* p, item* q)
{
    if (q == 0) return;
    u32 i = ((u32)q - (u32)p->data->p) / sizeof(item);
    u32 tl = p->max + 1;
    node* a = p->n->p;
    p->free++;
    node* t = &a[tl]; node* x = &a[i];
    x->next = tl;
    x->prev = t->prev;
    a[t->prev].next = i;
    t->prev = i;
}
