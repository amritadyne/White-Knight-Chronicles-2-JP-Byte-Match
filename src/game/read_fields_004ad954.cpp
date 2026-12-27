/* Script command: copies its values into the fields of the current record. */
#include "wkc2.h"

struct Value {
    int type, value;
};

extern "C" struct P {
    int a, b;
};

struct Record {
    int a, b, c;
    int count;
    u16 d, e;
    P* list;
};

struct Manager {
    char pad_1[4];
    int k;
    char pad_2[64];
    void* heap;
    Record* recs;
    char pad_3[4];
    int cur;
};

extern Manager* g_004ad954_0;

extern "C" {
int fn_00041b4c(Value*);
char* fn_00041bd0(Value*);
void* fn_0037a39c(void*, int);
void* fn_00031c3c(void*, u32, int, int);
void* fn_00bc2f30(void*, int, u32);
}

extern "C" {
static __attribute__((noinline, pure)) bool stub_004aaec8(Manager* m) {
    asm("");
    return (bool)1;
}
int fn_004ad954(Value* args) {
    Manager* m = g_004ad954_0;
    if (!stub_004aaec8(m)) {
        return 0;
    }
    Record* r = &m->recs[m->cur];
    void* heap_ptr = fn_0037a39c(m->heap, 0);
    u32 count = fn_00041b4c(args++);
    r->d = 1;
    r->e = 1;
    r->count = count;
    r->a = 0;
    r->b = 0;
    r->list = 0;
    r->a = fn_00041b4c(args++);
    u32 size = count * 8;
    r->b = fn_00041b4c(args++);
    r->list = (P*)fn_00031c3c(heap_ptr, size, 16, 0);
    if (r->list) {
        fn_00bc2f30(r->list, 0, size);
    }
    g_004ad954_0->k = 0;
    return 1;
}
}
