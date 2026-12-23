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
    char pad_1[8];
};

struct Record {
    char* a;
    int b, count;
    It* list;
    u8 f;
};

struct Manager {
    int k;
    char pad_2[72];
    void* heap;
    int count;
    int cur;
    Record* recs;
};

extern Manager* g_0047b2b4_0;

extern "C" {
int fn_00041b4c(Value*);
char* fn_00041bd0(Value*);
void* fn_0037a39c(void*, int);
void* fn_00031c3c(void*, u32, int, int);
void* fn_00bc2f30(void*, int, u32);
}

extern "C" {
int fn_0047b2b4(Value* args, int argc) {
    if (!g_0047b2b4_0->heap) {
        return 0;
    }
    if (!g_0047b2b4_0->recs) {
        return 0;
    }
    if (!g_0047b2b4_0->count) {
        return 0;
    }
    void* heap_ptr = fn_0037a39c(g_0047b2b4_0->heap, 0);
    if (!heap_ptr) {
        return 0;
    }
    if (!fn_0037a3c4(g_0047b2b4_0->heap, 1)) {
        return 0;
    }
    Record* r = &g_0047b2b4_0->recs[g_0047b2b4_0->cur];
    char* set = fn_00041bd0(args++);
    int y = fn_00041b4c(args++);
    int z = fn_00041b4c(args++);
    r->a = set;
    r->b = y;
    if (z) {
        r->count = z;
        u32 size = z * sizeof(It);
        r->list = (It*)fn_00031c3c(heap_ptr, size, 16, 0);
        fn_00bc2f30(r->list, 0, size);
    }
    if (argc > 2) {
        r->f = fn_00041b4c(args++);
    } else {
        r->f = 0;
    }
    g_0047b2b4_0->k = 0;
    return 1;
}
}
