/* Script command: copies its values into the fields of the current record. */
#include "wkc2.h"

struct Value {
    int type, value;
};

struct E {
    int a, b, c;
    u8 d, e;
    inline E() : a(0), b(0), c(0), d(0), e(0) {
    }
};

void* operator new(__SIZE_TYPE__, void* p) throw();
inline void* operator new(__SIZE_TYPE__, void* p) throw() {
    return p;
}
struct T {
    char pad_1[48];
    u32 max, count;
    E* list;
};

extern T* g_00444ad0_0;

extern "C" {
int fn_00041b4c(Value*);
static __attribute__((noinline, pure)) bool stub_00442f2c(T* a) {
    bool r;
    __asm__ volatile("" : "=r"(r) : "r"(a));
    return r;
}
int fn_00444ad0(Value* args) {
    T* t = g_00444ad0_0;
    if (!stub_00442f2c(t)) {
        return 0;
    }
    if (t->count >= t->max) {
        return 0;
    }
    E* e = new (t->list + t->count) E;
    if (!e) {
        return 0;
    }
    e->a = fn_00041b4c(args++);
    e->b = fn_00041b4c(args++);
    e->c = fn_00041b4c(args++);
    e->d = fn_00041b4c(args++);
    e->e = fn_00041b4c(args++);
    g_00444ad0_0->count++;
    return 1;
}
}
