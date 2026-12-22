#include "wkc2.h"
struct fl_e { u16 prev; u16 next; u16 data; };
template <class T> struct fl_pool { fl_e** list; T** items; u32 cap; u32 count; };
template <class T> static inline void fl_push(fl_pool<T>* p, T* t) {
    if (t == 0) return;
    u32 i = (u32)((char*)t - (char*)*p->items) / sizeof(T);
    p->count++;
    fl_e* e = *p->list;
    u32 s = p->cap + 1;
    fl_e* h = &e[s];
    fl_e* n = &e[i];
    n->next = h->next;
    n->prev = s;
    e[h->next].prev = i;
    h->next = i;
}
struct I_00c1bd90 { u32 w[9]; };
extern "C" void fn_00c1bd90(fl_pool<I_00c1bd90>* p, I_00c1bd90* t)
{
    fl_push(p, t);
}
struct I_00c1c6ec { u32 w[9]; };
extern "C" void fn_00c1c6ec(fl_pool<I_00c1c6ec>* p, I_00c1c6ec* t)
{
    fl_push(p, t);
}
