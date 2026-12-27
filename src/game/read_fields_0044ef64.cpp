/* Script command: copies its values into the fields of the current record. */
#include "wkc2.h"

struct Value {
    int type, value;
};

extern "C" void* fn_0037a3c4(void*, int);

extern "C" u32 fn_000343e0(void*, char*, int, int, int);
struct Record {
    char pad_1[8];
    u32 a;
    u32 b;
    char pad_2[28];
};

struct Manager {
    char pad_3[1308];
    void* heap;
    char pad_4[4];
    int cur;
    Record* recs;
};

extern Manager* g_0044ef64_0;

extern "C" {
char* fn_00041bd0(Value*);
}

extern "C" {
static __attribute__((noinline)) void stub_0044ecb8(Manager* m, u32 id) {
    asm("");
}
static __attribute__((noinline)) void stub_0044ee48(Manager* m, u32 id) {
    asm("");
}
int fn_0044ef64(Value* args) {
    char* size = fn_00041bd0(args++);
    char* t = fn_00041bd0(args++);
    void* heap_ptr = fn_0037a3c4(g_0044ef64_0->heap, 1);
    if (!heap_ptr) {
        return 0;
    }
    Record* r = &g_0044ef64_0->recs[g_0044ef64_0->cur];
    r->a = fn_000343e0(heap_ptr, size, 0, 0, 0);
    r->b = fn_000343e0(heap_ptr, t, 0, 0, 0);
    stub_0044ecb8(g_0044ef64_0, r->a);
    stub_0044ee48(g_0044ef64_0, r->b);
    return 1;
}
}
