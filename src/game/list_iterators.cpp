// Constructs an iterator, which holds a reference to its list.
#include "wkc2.h"

extern "C" void fn_00b2df78(void*);

inline void* operator new(__SIZE_TYPE__, void* p) { return p; }

struct list_range {
    u32 first;
    u32 last;
};

struct list_iterator_base {
    u32 at;
    void* list;

    list_iterator_base(void* l, u32 a) : at(a), list(l) {
        if (l) fn_00b2df78(l);
    }
};

struct list_iterator : list_iterator_base {
    u32 end;

    list_iterator(void* l, u32 a, u32 e) : list_iterator_base(l, a), end(e) {}
};

static inline list_iterator* make_iterator(void* s, void* l, const list_range& r) {
    return new (s) list_iterator(l, r.first, r.last);
}

extern "C" {



struct range_list_00b64af8 {
    char pad_0[16];
    list_range range;
};

list_iterator* fn_00b64af8(void* s, range_list_00b64af8* l) {
    return make_iterator(s, l, l->range);
}

struct range_list_00b64bb8 {
    char pad_0[16];
    list_range range;
};

list_iterator* fn_00b64bb8(void* s, range_list_00b64bb8* l) {
    return make_iterator(s, l, l->range);
}

struct range_list_00b65f70 {
    char pad_0[20];
    list_range range;
};

list_iterator* fn_00b65f70(void* s, range_list_00b65f70* l) {
    return make_iterator(s, l, l->range);
}

}
