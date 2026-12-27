/* Script command: copies its values into the fields of the current record. */
#include "wkc2.h"

struct Value {
    int type, value;
};

struct E {
    char pad_1[4];
    u16 v[8];
    u16 c, a, b;
    char pad_2[18];
};

struct T {
    char pad_3[48];
    E* list;
    u32 x;
    int cur;
};

extern T* g_00437914_0;

extern "C" {
int fn_00041b4c(Value*);
static __attribute__((noinline, pure)) bool stub_00436534(T* a, int b) {
    bool r;
    __asm__ volatile("" : "=r"(r) : "r"(a), "r"(b));
    return r;
}
int fn_00437914(Value* args) {
    T* t = g_00437914_0;
    if (!stub_00436534(t, -1)) {
        return 0;
    }
    E* e = &t->list[t->cur];
    Value* v = args;
    for (int i = 0; i < 8; i++) {
        e->v[i] = fn_00041b4c(args++);
    }
    e->a = fn_00041b4c(args++);
    e->b = fn_00041b4c(args++);
    u16 k = fn_00041b4c(args++);
    e->c = k * 10;
    return 1;
}
}
