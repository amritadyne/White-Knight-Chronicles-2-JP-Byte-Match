/* Script command: makes room for as many records as its value says and
   clears them. */
#include "wkc2.h"

struct Value {
    int type, value;
};

struct Record {
    int id;
    u16 count;
    char pad_1[2];
    int* list;
};

struct Manager {
    char pad_2[2384];
    void* heap;
    char pad_3[480];
    Record* recs;
    char pad_4[2];
    u16 cur;
    u16 k;
    char pad_5[70];
    u32 total;
};

extern Manager* g_0042c790_0;

extern "C" {
int fn_00041b4c(Value*);
char* fn_00041bd0(Value*);
void* fn_0037a39c(void*, int);
void* fn_00031c3c(void*, u32, int, int);
void* fn_00bc2f30(void*, int, u32);
}

extern "C" {
int fn_0042c790(Value* args) {
    int id = fn_00041b4c(args++);
    int count = fn_00041b4c(args);
    Record* r = &g_0042c790_0->recs[g_0042c790_0->cur];
    r->id = id;
    r->count = count;
    void* heap_ptr = fn_0037a39c(g_0042c790_0->heap, 0);
    u32 size = count * sizeof(int);
    int* p = (int*)fn_00031c3c(heap_ptr, size, 16, 0);
    g_0042c790_0->total += size;
    if (!p) {
        return 0;
    }
    fn_00bc2f30(p, 0, size);
    r->list = p;
    g_0042c790_0->k = 0;
    return 1;
}
}
