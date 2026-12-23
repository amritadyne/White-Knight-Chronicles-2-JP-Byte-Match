#include "wkc2.h"
struct fl_e { u16 prev; u16 next; u16 data; };
template <class T> struct fl_pool { fl_e** list; T** items; u32 cap; u32 count; };
template <class T> static inline T* fl_pop(fl_pool<T>* p) {
    if (p->list == 0 || p->items == 0 || p->cap == 0 || p->count == 0)
        return 0;
    p->count--;
    fl_e* e = *p->list;
    u32 s = p->cap + 1;
    fl_e* h = &e[s];
    fl_e* n = &e[h->next];
    T* r = &(*p->items)[n->data];
    u16 nx = n->next;
    e[nx].prev = s;
    h->next = nx;
    return r;
}
struct I_00c15b14 { u32 w[2]; };
extern "C" I_00c15b14* fn_00c15b14(fl_pool<I_00c15b14>* p)
{
    return fl_pop(p);
}
struct I_00c1be84 { u32 w[2]; };
extern "C" I_00c1be84* fn_00c1be84(fl_pool<I_00c1be84>* p)
{
    return fl_pop(p);
}
