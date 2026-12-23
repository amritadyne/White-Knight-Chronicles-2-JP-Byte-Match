/* Script command: copies its values into the fields of the current record. */
#include "wkc2.h"

struct Value {
    int type, value;
};

struct Record {
    char pad_1[20];
    u32 rest : 24;
    u32 hi : 4;
    u32 lo : 4;
    int z;
};

struct Manager {
    char pad_2[2900];
    Record* recs;
    char pad_3[2];
    u16 cur;
};

extern Manager* g_0042860c_0;

extern "C" {
int fn_00041b4c(Value*);
char* fn_00041bd0(Value*);
}

extern "C" {
bool fn_0042860c(Value* args, int argc) {
    int v = fn_00041b4c(args++);
    Record* r = &g_0042860c_0->recs[g_0042860c_0->cur];
    r->hi = v;
    if (argc > 1) {
        r->lo = fn_00041b4c(args);
    }
    return 1;
}
}
