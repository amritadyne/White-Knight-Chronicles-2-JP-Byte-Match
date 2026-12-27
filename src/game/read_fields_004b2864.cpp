/* Script command: copies its values into the fields of the current record. */
#include "wkc2.h"

// Unused: the order of two operands follows the number of declarations.
extern int unused_0, unused_1, unused_2, unused_3, unused_4, unused_5, unused_6, unused_7, unused_8;

struct Value {
    int type, value;
};

extern "C" void* fn_0037a3c4(void*, int);
struct P {
    int a;
    u8 b;
};

struct It {
    char pad_1[60];
    P v[11];
};

struct Record {
    char pad_2[28];
    u16 count;
    char pad_3[2];
    It* list;
};

struct Manager {
    int k;
    char pad_4[4];
    void* heap;
    int count;
    int cur;
    Record* recs;
};

static inline It* at(It* l, int k) {
    return &l[k];
}
extern Manager* g_004b2864_0;

extern "C" {
int fn_00041b4c(Value*);
char* fn_00041bd0(Value*);
}

extern "C" {
int fn_004b2864(Value* args) {
    if (!g_004b2864_0->recs) {
        return 0;
    }
    if (!g_004b2864_0->count) {
        return 0;
    }
    if (!g_004b2864_0->heap) {
        return 0;
    }
    if (!fn_0037a3c4(g_004b2864_0->heap, 1)) {
        return 0;
    }
    Record* r = &g_004b2864_0->recs[g_004b2864_0->cur];
    if (!r->list) {
        return 0;
    }
    if (!r->count) {
        return 0;
    }
    It* l = r->list;
    int k = g_004b2864_0->k;
    int count = fn_00041b4c(args++);
    for (int i = 0; i != count; i++) {
        int x = fn_00041b4c(args++);
        int y = fn_00041b4c(args++);
        l[k - 1].v[i].a = x;
        l[k - 1].v[i].b = y;
    }
    return 1;
}
}
