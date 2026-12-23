/* Script command: makes room for as many records as its value says and
   clears them. */
#include "wkc2.h"

struct Value {
    int type, value;
};

struct Record {
    int id;
    char pad_1[16];
};

struct Manager {
    char pad_2[2880];
    void* heap;
    char pad_3[32];
    Record* recs;
    u16 count;
    u16 cur;
    char pad_4[24];
    u32 total;
};

extern Manager* g_0042c2cc_0;

extern "C" {
int fn_00041b4c(Value*);
char* fn_00041bd0(Value*);
void* fn_0037a39c(void*, int);
void* fn_00031c3c(void*, u32, int, int);
void* fn_00bc2f30(void*, int, u32);
}

extern "C" {
static __attribute__((noinline)) int stub_0042bb68(Record* r) {
    asm("");
    return (int)1;
}
int fn_0042c2cc(Value* args) {
    int count = fn_00041b4c(args);
    void* heap_ptr = fn_0037a39c(g_0042c2cc_0->heap, 0);
    u32 size = count * sizeof(Record);
    Record* p = (Record*)fn_00031c3c(heap_ptr, size, 16, 0);
    g_0042c2cc_0->total += size;
    if (!p) {
        return 0;
    }
    fn_00bc2f30(p, 0, size);
    for (int i = 0; i != count; i++) {
        stub_0042bb68(&p[i]);
    }
    g_0042c2cc_0->recs = p;
    g_0042c2cc_0->count = count;
    g_0042c2cc_0->cur = 0;
    return 1;
}
}
