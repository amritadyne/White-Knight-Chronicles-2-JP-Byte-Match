/* Script command: copies its values into the fields of the current record. */
#include "wkc2.h"

struct Value {
    int type, value;
};

struct Record {
    char pad_1[12];
    int a;
    int b;
    int c;
    int d;
    int g;
    int heap_ptr;
    int e;
    int f;
    char pad_2[20];
    int k;
    int size;
    int l;
    char pad_3[4];
};

struct Manager {
    char pad_4[8];
    u8 mode;
    char pad_5[8];
    int n1;
    Record* r1;
    char pad_6[8];
    int n2;
    Record* r2;
};

extern Manager* g_0044ca60_0;
static inline Record* cur() {
    return g_0044ca60_0->mode ? &g_0044ca60_0->r2[g_0044ca60_0->n2] : &g_0044ca60_0->r1[g_0044ca60_0->n1];
}
extern Manager* g_0044ca60_0;

extern "C" {
int fn_00041b4c(Value*);
char* fn_00041bd0(Value*);
}

extern "C" {
bool fn_0044ca60(Value* args) {
    Record* r;
    if (g_0044ca60_0->mode) {
        r = &g_0044ca60_0->r2[g_0044ca60_0->n2];
    } else {
        r = &g_0044ca60_0->r1[g_0044ca60_0->n1];
    }
    r->l = fn_00041b4c(args);
    return 1;
}
}
