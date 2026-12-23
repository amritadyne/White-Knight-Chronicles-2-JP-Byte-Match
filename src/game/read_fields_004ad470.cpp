/* Script command: copies its values into the fields of the current record. */
#include "wkc2.h"

struct Value {
    int type, value;
};

struct E {
    int a, b;
    int count;
    void* data;
};

struct T {
    u32 z;
    int state;
    char pad_1[64];
    u32 heap;
    char pad_2[24];
    E* list;
    u32 x;
    int cur;
};

extern T* g_004ad470_0;

extern "C" {
int fn_00041b4c(Value*);
void* fn_0037a39c(u32, int);
void* fn_00031c3c(void*, u32, int, int);
void* fn_00bc2f30(void*, int, u32);
static __attribute__((noinline, pure)) bool stub_004aaec8(T* a) {
    bool r;
    __asm__ volatile("" : "=r"(r) : "r"(a));
    return r;
}
int fn_004ad470(Value* args) {
    T* t = g_004ad470_0;
    if (!stub_004aaec8(t)) {
        return 0;
    }
    void* heap_ptr = fn_0037a39c(t->heap, 0);
    E* e = &g_004ad470_0->list[g_004ad470_0->cur];
    int count = fn_00041b4c(args++);
    e->a = 0;
    e->count = 0;
    e->data = 0;
    e->data = fn_00031c3c(heap_ptr, count * 4, 16, 0);
    if (e->data) {
        fn_00bc2f30(e->data, 0, count * 4);
        e->count = count;
        e->a = fn_00041b4c(args++);
    }
    g_004ad470_0->state = 0;
    return 1;
}
}
