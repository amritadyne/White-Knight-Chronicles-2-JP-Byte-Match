/* Script command: copies its values into the fields of the current record. */
#include "wkc2.h"

struct Value {
    int type, value;
};

extern "C" void* fn_0037a3c4(void*, int);
union Any {
    int i;
    char c[4];
};

struct Sub {
    Any a;
    u16 b;
    char pad_1[142];
};

struct Record {
    char pad_2[28];
    u16 count;
    char pad_3[2];
    Sub* list;
};

struct Manager {
    int k;
    char pad_4[4];
    void* heap;
    int count;
    int cur;
    Record* recs;
};

extern Manager* g_004b2b3c_0;

extern "C" {
int fn_00041b4c(Value*);
char* fn_00041bd0(Value*);
}

extern "C" {
int fn_004b2b3c(Value* args) {
    if (!g_004b2b3c_0->recs) {
        return 0;
    }
    if (!g_004b2b3c_0->count) {
        return 0;
    }
    if (!g_004b2b3c_0->heap) {
        return 0;
    }
    if (!fn_0037a3c4(g_004b2b3c_0->heap, 1)) {
        return 0;
    }
    if (!g_004b2b3c_0->recs[g_004b2b3c_0->cur].list) {
        return 0;
    }
    if (!g_004b2b3c_0->recs[g_004b2b3c_0->cur].count) {
        return 0;
    }
    Sub* r = &g_004b2b3c_0->recs[g_004b2b3c_0->cur].list[g_004b2b3c_0->k];
    g_004b2b3c_0->k++;
    int x = fn_00041b4c(args++);
    int y = fn_00041b4c(args);
    r->a.i = x;
    r->b = y;
    return 1;
}
}
