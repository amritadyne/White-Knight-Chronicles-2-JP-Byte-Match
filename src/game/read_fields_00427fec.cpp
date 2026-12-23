/* Script command: copies its values into the fields of the current record. */
#include "wkc2.h"

struct Value {
    int type, value;
};

union Any {
    int i;
    char c[4];
};

struct Record {
    char pad_1[8];
    Any* list;
};

struct Manager {
    char pad_2[2924];
    Record* recs;
    char pad_3[2];
    u16 cur;
    u16 k;
};

extern Manager* g_00427fec_0;

extern "C" {
int fn_00041b4c(Value*);
char* fn_00041bd0(Value*);
}

extern "C" {
bool fn_00427fec(Value* args) {
    int v = fn_00041b4c(args);
    g_00427fec_0->recs[g_00427fec_0->cur].list[g_00427fec_0->k].i = v;
    g_00427fec_0->k++;
    return 1;
}
}
