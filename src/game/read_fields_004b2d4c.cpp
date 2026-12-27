/* Script command: copies its values into the fields of the current record. */
#include "wkc2.h"

// Unused: the order of two operands follows the number of declarations.
extern int unused_0, unused_1, unused_2, unused_3, unused_4, unused_5, unused_6, unused_7, unused_8, unused_9, unused_10, unused_11;

struct Value {
    int type, value;
};

extern "C" void* fn_0037a3c4(void*, int);
struct P {
    int a;
    char* b;
    char* c;
};

struct It {
    char pad_1[20];
    P v[3];
    char pad_2[92];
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

extern Manager* g_004b2d4c_0;

extern "C" {
int fn_00041b4c(Value*);
char* fn_00041bd0(Value*);
}

extern "C" {
int fn_004b2d4c(Value* args) {
    if (!g_004b2d4c_0->recs) {
        return 0;
    }
    if (!g_004b2d4c_0->count) {
        return 0;
    }
    if (!g_004b2d4c_0->heap) {
        return 0;
    }
    if (!fn_0037a3c4(g_004b2d4c_0->heap, 1)) {
        return 0;
    }
    Record* r = &g_004b2d4c_0->recs[g_004b2d4c_0->cur];
    if (!r->list) {
        return 0;
    }
    if (!r->count) {
        return 0;
    }
    It* l = r->list;
    int k = g_004b2d4c_0->k;
    int count = fn_00041b4c(args++);
    for (int i = 0; i != count; i++) {
        int x = fn_00041b4c(args++);
        char* y = fn_00041bd0(args++);
        char* z = fn_00041bd0(args++);
        l[k - 1].v[i].a = x;
        l[k - 1].v[i].b = y;
        l[k - 1].v[i].c = z;
    }
    return 1;
}
}
