/* Script command: copies its values into the fields of the current record. */
#include "wkc2.h"

struct Value {
    int type, value;
};

extern "C" struct It {
    char pad_1[8];
};

struct Record {
    int a;
    u16 k, count;
    It* list;
};

extern "C" {
void* fn_00031c3c(void*, u32, int, int);
void* fn_00bc2f30(void*, int, u32);
}
static inline It* mk(void* heap_ptr, int count) {
    if (!count) {
        return 0;
    }
    return (It*)fn_00031c3c(heap_ptr, count * sizeof(It), 16, 0);
}
struct Manager {
    char pad_2[424];
    void* heap;
    Record* recs;
    u32 count;
    u32 cur;
};

extern Manager* g_00476308_0;

extern "C" {
int fn_00041b4c(Value*);
char* fn_00041bd0(Value*);
void* fn_0037a39c(void*, int);
void* fn_00031c3c(void*, u32, int, int);
void* fn_00bc2f30(void*, int, u32);
}

extern "C" {
int fn_00476308(Value* args) {
    if (!g_00476308_0->heap) {
        return 0;
    }
    if (!g_00476308_0->recs) {
        return 0;
    }
    if (!g_00476308_0->count) {
        return 0;
    }
    if (g_00476308_0->cur >= g_00476308_0->count) {
        return 0;
    }
    void* heap_ptr = fn_0037a39c(g_00476308_0->heap, 0);
    if (!heap_ptr) {
        return 0;
    }
    int x = fn_00041b4c(args++);
    int count = fn_00041b4c(args);
    Record* r = &g_00476308_0->recs[g_00476308_0->cur];
    r->a = x;
    r->list = mk(heap_ptr, count);
    if (count and r->list) {
        fn_00bc2f30(r->list, 0, count * 8);
    }
    r->k = 0;
    r->count = count;
    return 1;
}
}
