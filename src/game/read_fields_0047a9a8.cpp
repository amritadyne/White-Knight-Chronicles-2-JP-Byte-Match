/* Script command: copies its values into the fields of the current record. */
#include "wkc2.h"

struct Value {
    int type, value;
};

extern "C" void* fn_0037a3c4(void*, int);
union Any {
    int i;
    u32 u;
    float f;
    char* size;
};

struct It {
    char pad_1[4];
};

struct Record {
    Any a;
    int b;
    int count;
    It* list;
};

struct Manager {
    int k;
    char pad_2[148];
    void* heap;
    int count;
    u32 cur;
    Record* recs;
};

extern Manager* g_0047a9a8_0;

extern "C" {
int fn_00041b4c(Value*);
char* fn_00041bd0(Value*);
void* fn_0037a39c(void*, int);
void* fn_00031c3c(void*, u32, int, int);
void* fn_00bc2f30(void*, int, u32);
}

extern "C" {
int fn_0047a9a8(Value* args) {
    if (!g_0047a9a8_0->heap) {
        return 0;
    }
    if (!g_0047a9a8_0->recs) {
        return 0;
    }
    if (g_0047a9a8_0->cur > g_0047a9a8_0->count) {
        return 0;
    }
    void* heap_ptr = fn_0037a39c(g_0047a9a8_0->heap, 0);
    if (!heap_ptr) {
        return 0;
    }
    if (!fn_0037a3c4(g_0047a9a8_0->heap, 1)) {
        return 0;
    }
    Record* r = &g_0047a9a8_0->recs[g_0047a9a8_0->cur++];
    char* set = fn_00041bd0(args++);
    int y = fn_00041b4c(args++);
    int z = fn_00041b4c(args++);
    r->a.size = set;
    r->b = y;
    if (z) {
        u32 size = z * sizeof(It);
        It* p = (It*)fn_00031c3c(heap_ptr, size, 16, 0);
        r->count = z;
        r->list = p;
        fn_00bc2f30(p, 0, size);
    } else {
        r->list = 0;
        r->count = 0;
    }
    g_0047a9a8_0->k = 0;
    return 1;
}
}
