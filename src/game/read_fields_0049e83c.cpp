/* Script command: copies its values into the fields of the current record. */
#include "wkc2.h"

struct Value {
    int type, value;
};

extern "C" {
int fn_00041b4c(Value*);
char* fn_00041bd0(Value*);
void* fn_0037a39c(void*, int);
void* fn_00031c3c(void*, u32, int, int);
}
struct A_ {
    int a, b, c;
};

struct B_ {
    int a, b;
};

struct Pool {
    void* heap;
    B_* b;
    int nb;
    A_* mem;
    int na;
    int cur;
};

struct Manager {
    char pad_1[112];
    Pool p1_;
    Pool p2_;
    char pad_2[3998];
    u16 z;
    bool k;
};

extern Manager* g_0049e83c_0;

extern "C" {
int fn_0049e83c(Value* args) {
    g_0049e83c_0->z = 0;
    void* heap_ptr;
    B_** b;
    int* nb;
    A_** mem;
    int* na;
    int* cur;
    if (g_0049e83c_0->k) {
        heap_ptr = g_0049e83c_0->p2_.heap;
        b = &g_0049e83c_0->p2_.b;
        nb = &g_0049e83c_0->p2_.nb;
        mem = &g_0049e83c_0->p2_.mem;
        na = &g_0049e83c_0->p2_.na;
        cur = &g_0049e83c_0->p2_.cur;
    } else {
        heap_ptr = g_0049e83c_0->p1_.heap;
        b = &g_0049e83c_0->p1_.b;
        nb = &g_0049e83c_0->p1_.nb;
        mem = &g_0049e83c_0->p1_.mem;
        na = &g_0049e83c_0->p1_.na;
        cur = &g_0049e83c_0->p1_.cur;
    }
    if (!heap_ptr) {
        return 0;
    }
    int x = fn_00041b4c(args);
    int y = fn_00041b4c(args + 1);
    A_* m = (A_*)fn_00031c3c(fn_0037a39c(heap_ptr, 0), (x * 12 + y * 8) & ~3, 16, 0);
    if (!m) {
        return 0;
    }
    *mem = m;
    *b = (B_*)(m + x);
    *nb = y;
    *na = x;
    *cur = 0;
    return 1;
}
}
