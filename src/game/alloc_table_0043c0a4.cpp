/* Script command: makes room for as many records as its value says and
   clears them. */
#include "wkc2.h"

struct Value {
    int type, value;
};

struct Record {
    char b[56];
};

struct Cur {
    u16 a, b, c, d, e, f, g, heap_ptr, i, j, k, l, m, count, o;
};

struct Manager {
    void* heap;
    Record* list;
    int count;
    int cur;
    Cur c;
};

extern Manager* g_0043c0a4_0;

extern "C" {
int fn_00041b4c(Value*);
void* fn_0037a39c(void*, int);
void* fn_00031c3c(void*, u32, int, int);
void* fn_00bc2f30(void*, int, u32);
}

extern "C" {
int fn_0043c0a4(Value* args) {
    void* heap_ptr = fn_0037a39c(g_0043c0a4_0->heap, 0);
    if (!heap_ptr) {
        return 0;
    }
    g_0043c0a4_0->count = fn_00041b4c(args);
    if (g_0043c0a4_0->count) {
        u32 size = g_0043c0a4_0->count * sizeof(Record);
        g_0043c0a4_0->list = (Record*)fn_00031c3c(heap_ptr, size, 16, 0);
        fn_00bc2f30(g_0043c0a4_0->list, 0, size);
    }
    g_0043c0a4_0->cur = 0;
    Cur* c = &g_0043c0a4_0->c;
    c->a = 0;
    c->b = 0;
    c->c = 0;
    c->d = 0;
    c->e = 0;
    c->f = 0;
    c->g = 0;
    c->heap_ptr = 0;
    c->i = 0;
    c->j = 0;
    c->k = 0;
    c->l = 0;
    c->m = 0;
    c->count = 0;
    c->o = 0;
    return 1;
}
}
