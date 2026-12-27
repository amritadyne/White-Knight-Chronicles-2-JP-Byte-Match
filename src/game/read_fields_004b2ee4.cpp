/* Script command: copies its values into the fields of the current record. */
#include "wkc2.h"

struct Value {
    int type, value;
};

extern "C" void* fn_0037a3c4(void*, int);
struct It {
    char pad_1[8];
    char* a;
    char* b;
    char* c;
    char pad_2[128];
};

struct Record {
    char pad_3[28];
    u16 count;
    char pad_4[2];
    It* list;
};

struct Manager {
    int k;
    char pad_5[4];
    void* heap;
    int count;
    int cur;
    Record* recs;
};

extern Manager* g_004b2ee4_0;

extern "C" {
char* fn_00041bd0(Value*);
}

extern "C" {
int fn_004b2ee4(Value* args) {
    if (!g_004b2ee4_0->recs) {
        return 0;
    }
    if (!g_004b2ee4_0->count) {
        return 0;
    }
    if (!g_004b2ee4_0->heap) {
        return 0;
    }
    if (!fn_0037a3c4(g_004b2ee4_0->heap, 1)) {
        return 0;
    }
    Record* r = &g_004b2ee4_0->recs[g_004b2ee4_0->cur];
    if (!r->list) {
        return 0;
    }
    if (!r->count) {
        return 0;
    }
    It* p = &r->list[g_004b2ee4_0->k - 1];
    char* x = fn_00041bd0(args++);
    char* y = fn_00041bd0(args++);
    char* z = fn_00041bd0(args++);
    p->a = x;
    p->b = y;
    p->c = z;
    return 1;
}
}
