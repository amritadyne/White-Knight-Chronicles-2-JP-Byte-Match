/* Script command: copies its values into the fields of the current record. */
#include "wkc2.h"

struct Value {
    int type, value;
};

struct P {
    u8 a, b, c, d;
};

struct Record {
    P v[65];
};

struct Manager {
    char pad_1[2368];
    Record* recs;
    char pad_2[2];
    u16 cur;
};

extern Manager* g_00429348_0;

extern "C" {
int fn_00041b4c(Value*);
char* fn_00041bd0(Value*);
}

extern "C" {
bool fn_00429348(Value* args, int argc) {
    Record* r = &g_00429348_0->recs[g_00429348_0->cur];
    for (int i = 0; i < argc; i++) {
        r->v[i].a = fn_00041b4c(args++);
    }
    return 1;
}
}
