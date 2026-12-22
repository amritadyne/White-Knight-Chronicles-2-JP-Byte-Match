// Hand-written: free-list pops. The pool holds a list of 6-byte
// links (prev, next, item index) with a sentinel after the last
// entry; a pop unlinks the first link and returns its item.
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

struct fl_00c159a8 { u32 w[513]; };

extern "C" {
fl_00c159a8* fn_00c159a8(fl_pool<fl_00c159a8>* p) { return fl_pop(p); }
}
