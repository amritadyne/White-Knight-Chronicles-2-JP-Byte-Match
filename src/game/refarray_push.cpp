// Push a reference-counted pointer onto a growable array: 27 identical
// template instances (412 bytes each). The element is constructed by
// placement new, so a throwing copy constructor (addReference) calls the
// placement operator delete in the landing pad; both constructions are
// written the same (&a->data[a->size]) so GCC shares one pad.
#include "wkc2.h"

extern "C" {
void fn_00b2df78(void*);
void fn_00b2e380(void*, u32);
void* fn_00b2e4dc(u32, int);
void fn_00bc8580(void*, void*, u32);
}
void operator delete(void*, void*) throw() __asm__("fn_00bcc290");
inline void* operator new(unsigned int, void* p) throw() { return p; }

struct rp_obj;
struct rp_ref {
    rp_obj* p;
    rp_ref(const rp_ref& o) : p(o.p) { if (p) fn_00b2df78(p); }
};
struct rp_array { u32 cap; u32 size; rp_ref* data; };

#define RP_PUSH(name) \
extern "C" void name(rp_array* a, const rp_ref& v) { \
    if (a->size < a->cap) { \
        new (&a->data[a->size]) rp_ref(v); \
        a->size++; \
        return; \
    } \
    u32 n = a->size + 4; \
    if (a->cap > n) return; \
    rp_ref* p = (rp_ref*)fn_00b2e4dc(n << 2, 16); \
    fn_00bc8580(p, a->data, a->size << 2); \
    if (a->data) fn_00b2e380(a->data, a->cap << 2); \
    a->data = p; \
    a->cap = n; \
    if (a->size < n) { \
        new (&a->data[a->size]) rp_ref(v); \
        a->size++; \
    } \
}

RP_PUSH(fn_00c5f7fc)
RP_PUSH(fn_00c5fde8)
RP_PUSH(fn_00c601fc)
RP_PUSH(fn_00c60fb0)
RP_PUSH(fn_00c613a4)
RP_PUSH(fn_00c61e58)
RP_PUSH(fn_00c61ff4)
RP_PUSH(fn_00c62190)
RP_PUSH(fn_00c63e78)
RP_PUSH(fn_00c64014)
RP_PUSH(fn_00c641b0)
RP_PUSH(fn_00c6434c)
RP_PUSH(fn_00c644e8)
RP_PUSH(fn_00c64684)
RP_PUSH(fn_00c6e4fc)
RP_PUSH(fn_00c6e698)
RP_PUSH(fn_00c6e834)
RP_PUSH(fn_00c6e9d0)
RP_PUSH(fn_00c6eb6c)
RP_PUSH(fn_00c6ed08)
RP_PUSH(fn_00c75be0)
RP_PUSH(fn_00c75d7c)
RP_PUSH(fn_00c78418)
RP_PUSH(fn_00c7880c)
RP_PUSH(fn_00c7ff10)
RP_PUSH(fn_00c848bc)
RP_PUSH(fn_00c84c88)
