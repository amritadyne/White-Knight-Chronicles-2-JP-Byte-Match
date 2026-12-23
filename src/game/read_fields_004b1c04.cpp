/* Script command: copies its values into the fields of the current record. */
#include "wkc2.h"

struct Value {
    int type, value;
};

struct P {
    int a, b;
};

struct Record {
    char pad_1[8];
    int count;
};

struct Manager {
    char pad_2[44];
    Record* recs;
    P* list;
    int k;
    int cur;
};

extern Manager* g_004b1c04_0;

extern "C" {
int fn_00041b4c(Value*);
char* fn_00041bd0(Value*);
}

extern "C" {
bool fn_004b1c04(Value* args) {
    P* p = &g_004b1c04_0->list[g_004b1c04_0->k];
    Record* r = &g_004b1c04_0->recs[g_004b1c04_0->cur - 1];
    p->a = fn_00041b4c(args++);
    p->b = fn_00041b4c(args);
    r->count++;
    g_004b1c04_0->k++;
    return 1;
}
}
