/* Script command: copies its values into the fields of the current record. */
#include "wkc2.h"

struct Value {
    int type, value;
};

struct Record {
    char pad_1[20];
    int v;
    char pad_2[36];
};

struct Set {
    char pad_3[4];
    Record* recs;
    char pad_4[4];
};

struct Manager {
    char pad_5[4];
    u16 cur;
    char pad_6[2];
    u8 mode;
    char pad_7[43];
    int n1;
    Set* s1;
    char pad_8[8];
    int n2;
    Set* s2;
};

extern Manager* g_0044c434_0;

extern "C" {
int fn_00041b4c(Value*);
char* fn_00041bd0(Value*);
}

extern "C" {
int fn_0044c434(Value* args) {
    int v = fn_00041b4c(args);
    Set* size;
    if (g_0044c434_0->mode) {
        size = &g_0044c434_0->s2[g_0044c434_0->n2];
    } else {
        size = &g_0044c434_0->s1[g_0044c434_0->n1];
    }
    if (!size->recs) {
        return 0;
    }
    size->recs[g_0044c434_0->cur].v = v;
    return 1;
}
}
